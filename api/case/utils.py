# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from collections import OrderedDict
from itertools import chain
from decimal import Decimal
from io import BytesIO
import xlwt
from django.contrib.admin.utils import label_for_field
from django.utils import formats, timezone
from django.db import models
from django.utils.encoding import force_str
from django.http import StreamingHttpResponse, HttpResponse
import json



def fields_for_model(model, fields=None, exclude=None):
    """
    返回一个model类`字段名`和`字段`组成的元组列表。
    """
    field_list = []
    opts = model._meta
    for f in sorted(chain(opts.concrete_fields, opts.many_to_many)):
        if fields is not None and f.name not in fields:
            continue
        if exclude and f.name in exclude:
            continue
        else:
            field_list.append((f.name, f))
    field_dict = OrderedDict(field_list)
    return field_dict

	
def display_for_value(value):
    """
    返回一个比较人性化的值。
    """
    if value is None:
        return ''
    elif isinstance(value, bool):
        return force_str(value)
    elif isinstance(value, (int, Decimal, float)):
        return formats.number_format(value)
    elif isinstance(value, models.query.QuerySet):
        return ', '.join(force_str(v) for v in [ force_str(i) for i in value ])
    elif isinstance(value, (list, tuple)):
        return ', '.join(force_str(v) for v in value)
    else:
        return force_str(value)

		
def display_for_field(value, field, empty_value_display):
    """返回某个模型字段的一个字段值"""
    if isinstance(value, dict):
        if 'bool' in value:
            value['bool'] = "是" if value['bool'] else "否"
        value = str(value).replace('{', '').replace('}', '').replace("'bool':", '')

    if getattr(field, 'flatchoices', None):
        return dict(field.flatchoices).get(value, empty_value_display)
    elif isinstance(field, (models.BooleanField, models.NullBooleanField)):
        boolchoice = {False: "否", True: "是"}
        return boolchoice.get(value)
    elif value is None:
        return empty_value_display
    elif isinstance(field, models.DateTimeField):
        return formats.localize(timezone.template_localtime(value))
    elif isinstance(field, (models.DateField, models.TimeField)):
        return formats.localize(value)
    elif isinstance(field, models.DecimalField):
        return formats.number_format(value, field.decimal_places)
    elif isinstance(field, (models.IntegerField, models.FloatField)):
        return formats.number_format(value)
    elif isinstance(field, models.ForeignKey) and value:
        rel_obj = field.related_model.objects.get(pk=value)
        return force_str(rel_obj)
    else:
        return display_for_value(value)
        
        
def make_hospital_to_excel(object_list=None):
    body_style = xlwt.XFStyle()
    ''' set borders '''
    borders = xlwt.Borders()
    borders.left = 1
    borders.right = 1
    borders.top = 1
    borders.bottom = 1
    ''' set title cell font '''
    font = xlwt.Font()
    font.bold = True
    ''' set title cell backgroup '''
    ''' 
    May be: 8 through 63. 0 = Black, 1 = White, 2 = Red, 3 = Green,
    4 = Blue, 5 = Yellow, 6 = Magenta, 7 = Cyan, 16 = Maroon,
    17 = Dark Green, 18 = Dark Blue, 19 = Dark Yellow , almost brown),
    20 = Dark Magenta, 21 = Teal, 22 = Light Gray, 23 = Dark Gray,
    '''
    pattern = xlwt.Pattern()
    pattern.pattern = xlwt.Pattern.SOLID_PATTERN
    pattern.pattern_fore_colour = 22
    title_style = xlwt.XFStyle()
    title_style.borders = borders
    title_style.font = font
    title_style.pattern = pattern
    body_style = xlwt.XFStyle()
    body_style.borders = borders
    if object_list is not None:
        model_name = object_list.model._meta.model_name
        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('{0}List'.format(model_name.capitalize()))
        model = object_list.model
        fields = fields_for_model(model)
        field_names = []
        field_verboses = []
        for attname, field in fields.items():
            field_names.append(attname)
            fv = label_for_field(attname, model)
            field_verboses.append(fv)
        for col in range(len(field_verboses)):
            ws.write(0, col, field_verboses[col], title_style)
        row = 1
        for obj in object_list:
            for index, field_name in enumerate(field_names):
                field = model._meta.get_field(field_name)
                value = field.value_from_object(obj)
                cell_value = display_for_field(value, field, empty_value_display='N/A')
                ws.write(row, index, cell_value, body_style)
            row += 1
        output = BytesIO()
        wb.save(output)
        output.seek(0)
        response = StreamingHttpResponse(output)
        response['content_type'] = 'application/octet-stream'
        response['charset'] = 'utf-8'
        response['Content-Disposition'] = 'attachment; filename="{0}{1}.xls"'.format(
            model_name.capitalize(), timezone.datetime.now().strftime('%Y%m%d%H%M'))
        return response
        
        
def make_to_excel(is_super, hospital_id, object_list=None):
    """
    传入某个模型的查询集（queryset）
    将查询集写入excel表格并响应以附件返回
    新增根据登录人医院id导出数据 新增参数hospital_id    2024.5.17 22:14 by liuW
    """
    body_style = xlwt.XFStyle()
    ''' set borders '''
    borders = xlwt.Borders()
    borders.left = 1
    borders.right = 1
    borders.top = 1
    borders.bottom = 1
    ''' set title cell font '''
    font = xlwt.Font()
    font.bold = True
    ''' set title cell backgroup '''
    ''' 
    May be: 8 through 63. 0 = Black, 1 = White, 2 = Red, 3 = Green,
    4 = Blue, 5 = Yellow, 6 = Magenta, 7 = Cyan, 16 = Maroon,
    17 = Dark Green, 18 = Dark Blue, 19 = Dark Yellow , almost brown),
    20 = Dark Magenta, 21 = Teal, 22 = Light Gray, 23 = Dark Gray,
    '''
    pattern = xlwt.Pattern()
    pattern.pattern = xlwt.Pattern.SOLID_PATTERN
    pattern.pattern_fore_colour = 22
    title_style = xlwt.XFStyle()
    title_style.borders = borders
    title_style.font = font
    title_style.pattern = pattern
    body_style = xlwt.XFStyle()
    body_style.borders = borders
    if object_list is not None:
        model_name = object_list.model._meta.model_name
        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('{0}List'.format(model_name.capitalize()))
        model = object_list.model
        fields = fields_for_model(model)
        field_names = []
        field_verboses = []
        for attname, field in fields.items():
            field_names.append(attname)
            fv = label_for_field(attname, model)
            field_verboses.append(fv)
        field_names.extend(['case__hospital', 'case__hospital__name', 'case__user','case__user__name'])
        field_verboses.extend(['医院ID', '医院名称', '录入医生ID', '录入医生'])  #新增名称  2024518by liuw

        if 'dena_120' in field_names:
            field_names.append('dena_120_data')
            field_verboses.append('dena_120_data')

        for col in range(len(field_verboses)):
            ws.write(0, col, field_verboses[col], title_style)
        row = 1

        def process_dena_120(value):
            if isinstance(value, dict):
                bool_value = value.pop('bool', None)
                dena_120_str = "是" if bool_value else "否" if bool_value is not None else ""
                remaining_str = str(value).replace('{', '').replace('}', '')
                return dena_120_str, remaining_str
            return value, ''

        if is_super:
            print("是超级管理员")
            for obj in object_list:
                for index, field_name in enumerate(field_names):

                    if field_name == 'case__hospital':
                        cell_value = obj.case.hospital.id if obj.case.hospital else ''  # 获取医院id
                    elif field_name == 'case__hospital__name':
                        cell_value = obj.case.hospital.name if obj.case.hospital else ''  # 获取医院名称
                    elif field_name == 'case__user':
                        cell_value = obj.case.user.id if obj.case.user else ''  # 获取用户id
                    elif field_name == 'case__user__name':
                        cell_value = obj.case.user.username if obj.case.user else ''  # 获取用户名
                    elif field_name == 'dena_120':
                        cell_value, dena_120_data = process_dena_120(obj.dena_120)
                        ws.write(row, field_names.index('dena_120_data'), dena_120_data, body_style)
                    else:
                        field = model._meta.get_field(field_name)
                        value = field.value_from_object(obj)
                        cell_value = display_for_field(value, field, empty_value_display='N/A')
                    ws.write(row, index, cell_value, body_style)
                row += 1
        else:
            print("不是超级管理员")
            filtered_object_list = [obj for obj in object_list if obj.case.hospital.id == hospital_id]
            for obj in filtered_object_list:
                for index, field_name in enumerate(field_names):
                    print(field_name)
                    if field_name == 'case__hospital':
                        cell_value = obj.case.hospital.id if obj.case.hospital else ''  # 获取医院id
                    elif field_name == 'case__hospital__name':
                        cell_value = obj.case.hospital.name if obj.case.hospital else ''  # 获取医院名称
                    elif field_name == 'case__user':
                        cell_value = obj.case.user.id if obj.case.user else ''  # 获取用户id
                    elif field_name == 'case__user__name':
                        cell_value = obj.case.user.username if obj.case.user else ''  # 获取用户名
                    elif field_name == 'dena_120' or field_name == 'dena_120_data':
                        cell_value, dena_120_data = process_dena_120(obj.dena_120)
                        if field_name == 'dena_120':
                            cell_value = cell_value
                        else:
                            cell_value = dena_120_data
                    else:
                        field = model._meta.get_field(field_name)
                        value = field.value_from_object(obj)
                        cell_value = display_for_field(value, field, empty_value_display='N/A')
                    ws.write(row, index, cell_value, body_style)
                row += 1

        output = BytesIO()
        wb.save(output)
        output.seek(0)
        response = StreamingHttpResponse(output)
        response['content_type'] = 'application/octet-stream'
        response['charset'] = 'utf-8'
        response['Content-Disposition'] = 'attachment; filename="{0}{1}.xls"'.format(
            model_name.capitalize(), timezone.datetime.now().strftime('%Y%m%d%H%M'))

        return response





def make_to_excel_light(is_super, hospital_id, object_list=None):
    """
    传入某个模型的查询集（queryset）
    将查询集写入excel表格并响应以附件返回
    新增根据登录人医院id导出数据 新增参数hospital_id    2024.5.17 22:14 by liuW
    """
    """
    目前只有出院table用了这个方法 因为只有这个表中有太多的json需要处理
    1对此方法进行了整理，
    2由于某些表中存在json字符串储存，要求excel导出的时候，将json串进行处理，true/false改为是否，剩余的部分再起一列进行展示，只能在这里对字段进行操作， 问题：1.不灵活
    2024.5.19 13:32 byliuW
    """
    def process_dict(value):
        if isinstance(value, dict):
            bool_value = value.pop('bool', None)
            bool_str = "是" if bool_value else "否" if bool_value is not None else ""
            remaining_str = json.dumps(value, ensure_ascii=False).replace('{', '').replace('}', '')
            return bool_str, remaining_str
        return value, ''

    def write_row(ws, row, obj, field_names):
        for index, field_name in enumerate(field_names):
            if field_name == 'case__hospital':
                cell_value = obj.case.hospital.id if obj.case.hospital else ''
            elif field_name == 'case__hospital__name':
                cell_value = obj.case.hospital.name if obj.case.hospital else ''
            elif field_name == 'case__user':
                cell_value = obj.case.user.id if obj.case.user else ''
            elif field_name == 'case__user__name':
                cell_value = obj.case.user.username if obj.case.user else ''
            elif field_name.endswith('_data'):
                continue
            else:
                field = model._meta.get_field(field_name)
                value = field.value_from_object(obj)
                if isinstance(value, dict):
                    cell_value, extra_data = process_dict(value)
                    ws.write(row, field_names.index(f'{field_name}_data'), extra_data, body_style)
                else:
                    cell_value = display_for_field(value, field, empty_value_display='N/A')
            ws.write(row, index, cell_value, body_style)

    body_style = xlwt.XFStyle()
    borders = xlwt.Borders()
    borders.left = 1
    borders.right = 1
    borders.top = 1
    borders.bottom = 1
    body_style.borders = borders

    font = xlwt.Font()
    font.bold = True
    pattern = xlwt.Pattern()
    pattern.pattern = xlwt.Pattern.SOLID_PATTERN
    pattern.pattern_fore_colour = 22
    title_style = xlwt.XFStyle()
    title_style.borders = borders
    title_style.font = font
    title_style.pattern = pattern

    if object_list is not None:
        model_name = object_list.model._meta.model_name
        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet(f'{model_name.capitalize()}List')
        model = object_list.model
        fields = fields_for_model(model)
        field_names = []
        field_verboses = []

        for attname, field in fields.items():
            field_names.append(attname)
            field_verboses.append(label_for_field(attname, model))

        field_names.extend(['case__hospital', 'case__hospital__name', 'case__user', 'case__user__name'])
        field_verboses.extend(['医院ID', '医院名称', '录入医生ID', '录入医生'])

        new_field_names = []
        new_field_verboses = []

        for field_name, field_verbose in zip(field_names, field_verboses):
            new_field_names.append(field_name)
            new_field_verboses.append(field_verbose)
            if 'dena_120' in field_name or 'tracheal_intubation' in field_name or 'noninvasive_ventilation' in field_name or 'ps_treatment' in field_name or 'status_preps' in field_name or 'phototherapy' in  field_name or 'rbc_transfusion' in field_name :  # 如果是 dict 字段
                new_field_names.append(f'{field_name}_data')
                new_field_verboses.append(f'{field_verbose}_数据')

        for col, verbose in enumerate(new_field_verboses):
            ws.write(0, col, verbose, title_style)

        row = 1

        if is_super:
            print("是超级管理员")
            for obj in object_list:
                write_row(ws, row, obj, new_field_names)
                row += 1
        else:
            print("不是超级管理员")
            filtered_object_list = [obj for obj in object_list if obj.case.hospital.id == hospital_id]
            for obj in filtered_object_list:
                write_row(ws, row, obj, new_field_names)
                row += 1

        output = BytesIO()
        wb.save(output)
        output.seek(0)
        response = StreamingHttpResponse(output)
        response['content_type'] = 'application/octet-stream'
        response['charset'] = 'utf-8'
        response['Content-Disposition'] = f'attachment; filename="{model_name.capitalize()}{timezone.datetime.now().strftime("%Y%m%d%H%M")}.xls"'

        return response



"""
eg:

`views:`

def download(request):
    objects = User.objects.all() # queryset.
    return make_to_excel(objects) #return

"""