from django.db import models


class Case(models.Model):
    user = models.ForeignKey(
        'account.User', verbose_name="创建用户", on_delete=models.CASCADE)
    hospital = models.ForeignKey(
        'account.Hospital', verbose_name="所在医院", on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True)

    number = models.CharField("病例号", max_length=254)
    type = models.CharField("病例类型", max_length=10, default="极低体重")

    class Meta:
        verbose_name = "病例表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.number


class RuyuanTable(models.Model):
    case = models.ForeignKey('Case', on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True)

    date_ruyuan = models.DateField("入院日期")
    mom_age = models.PositiveSmallIntegerField("母亲年龄")
    preg_num = models.PositiveSmallIntegerField("母亲孕次")
    part_num = models.PositiveSmallIntegerField("母亲产次")
    fetus_num = models.CharField("此次妊娠胎数", max_length=10, help_text="单胎、双胎、多胎")
    has_full_pi = models.BooleanField("孕期是否完整产检", default=False, blank=True)
    has_used_gc = models.BooleanField(
        "产前是否足量足疗程应用糖皮质激素促胎肺成熟", default=False, blank=True)

    # ENUM_COMPLICATIONS = [
    #     (0, '妊娠期糖尿病'),
    #     (1, '妊娠期高血压'),
    #     (2, '慢性高血压'),
    #     (3, '子痫前期'),
    #     (4, '子痫'),
    #     (5, '胎膜早破'),
    #     (6, '胎盘早剥'),
    #     (7, '前置胎盘'),
    #     (8, '免疫性疾病（包括系统性红斑狼疮，干燥综合征等结缔组织病）'),
    #     (9, '绒毛膜羊膜炎'),
    #     (10, '其他'),
    # ]
    complications = models.JSONField("合并症", default=list, blank=True)

    # ENUM_DELIVERY_METHODS = [
    #     (0, '经阴道顺产'),
    #     (1, '经阴道产钳或胎头吸引助产'),
    #     (2, '剖宫产'),
    # ]
    delivery_method = models.CharField("分娩方式", max_length=254)
    date_born = models.DateTimeField("新生儿出生时间")  # 年月日时分

    # ENUM_GENDER = [
    #     (0, '男'),
    #     (1, '女'),
    # ]
    baby_gender = models.CharField("新生儿性别", max_length=10)
    baby_ga = models.PositiveSmallIntegerField("新生儿出生胎龄")  # 周天 转化成总天数
    baby_weight = models.PositiveSmallIntegerField("新生儿出生体重")  # 整数，单位：克
    baby_height = models.FloatField("新生儿出生身长")  # 保留一位小数，单位：厘米
    baby_head_circ = models.FloatField("新生儿出生头围")  # 保留一位小数，单位：厘米

    apgar_1min = models.PositiveSmallIntegerField(
        "阿氏评分（1分钟）", default=0, blank=True)  # 0-10整数
    apgar_5mins = models.PositiveSmallIntegerField(
        "阿氏评分（5分钟）", default=0, blank=True)  # 0-10整数
    apgar_10mins = models.PositiveSmallIntegerField(
        "阿氏评分（10分钟）", default=0, blank=True)  # 0-10整数

    # 如果‘是’的话就要填‘resuscitation_rescue_measures’
    has_rescue = models.BooleanField("是否有产房内复苏抢救", default=False, blank=True)

    # ENUM_RESCUE_METHODS = [
    #     (0, '常压给氧'),
    #     (1, '面罩正压通气'),
    #     (2, '气管插管'),
    #     (3, '胸外按压'),
    #     (4, '肾上腺素'),
    # ]
    rescues = models.JSONField("抢救措施", default=list, blank=True)

    # 保留一位小数，单位：摄氏度
    body_temperature = models.FloatField("入室体温", default=0., blank=True)

    class Meta:
        verbose_name = "入院表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{str(self.case)} 第 {self.days} 天入院表"


class ZhuyuanTable(models.Model):
    case = models.ForeignKey('Case', on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True)

    date_zhuyuan = models.DateField("住院日期")
    days = models.PositiveSmallIntegerField("第几天")
    baby_ga = models.PositiveSmallIntegerField("新生儿校正胎龄")  # 周天 转化成总天数
    baby_weight = models.PositiveSmallIntegerField(
        "今日体重", default=0, blank=True)  # 整数，单位：克
    baby_height = models.FloatField(
        "今日身长", default=0., blank=True)  # 保留一位小数，单位：厘米
    baby_head_circ = models.FloatField(
        "今日头围", default=0., blank=True)  # 保留一位小数，单位：厘米

    # 肠内营养： 不填项目默认为“0”
    breast_milk = models.FloatField(
        "母乳(67kcal/100ml)", default=0., blank=True)  # 保留一位小数，单位：ml
    # breast_milk_fortifier_list = [
    #     ('0', '雀巢'),
    #     ('1', '雅培'),
    #     ('2', '美赞臣'),
    #     ('3', '其他'),
    # ]
    breast_enhancer = models.JSONField(
        "母乳强化剂", default=dict, blank=True)

    premature_formulas = models.FloatField(
        "早产儿配方奶(81kcal/100ml)", default=0., blank=True)  # 保留一位小数，单位：ml
    postdischarge_formulas = models.FloatField(
        "早产儿出院后配方奶(74kcal/100ml)", default=0., blank=True)  # 保留一位小数，单位：ml
    normal_formulas = models.FloatField(
        "足月儿配方奶(67kcal/100ml)", default=0., blank=True)  # 保留一位小数，单位：ml

    # 肠外营养： 不填项目默认为“0”
    amino_acid = models.FloatField(
        "氨基酸", default=0., blank=True)  # 保留一位小数，单位：g/kg/d
    fat_emulsion = models.FloatField(
        "脂肪乳", default=0., blank=True)  # 保留一位小数，单位：g/kg/d
    glucose = models.FloatField(
        "葡萄糖", default=0., blank=True)  # 保留一位小数，单位：g/kg/d
    calcium = models.FloatField(
        "钙", default=0., blank=True)  # 保留一位小数，单位：g/kg/d
    phosphorus = models.FloatField(
        "磷", default=0., blank=True)  # 保留一位小数，单位：g/kg/d
    vitamin_d = models.FloatField(
        "维生素D", default=0., blank=True)  # 保留一位小数，单位：g/kg/d
    iron = models.FloatField(
        "铁剂", default=0., blank=True)  # 保留一位小数，单位：g/kg/d

    # 化验： 检查的次数不定
    bre = models.JSONField(
        "血常规: [[WBC(10^9/L),HGB(g/L),PLT(10^9/L),Time(H:m)],]", default=list, blank=True)
    crp = models.JSONField("[[CRP(10^9/L),Time(H:m)],]",
                           default=list, blank=True)
    bil_pcv = models.JSONField(
        "末梢血胆红素和末梢血红细胞压积：[[BIL(mg/dl),PCV(%),Time(H:m)],]", default=list, blank=True)
    glu = models.JSONField(
        "血糖：[[GLU(mg/dl),Time(H:m)],]", default=list, blank=True)
    be = models.JSONField(
        "生化：[[ALT(U/L),GGT(U/L),TBA(umol/L),ALP(U/L),Ca(umol/L),P(umol/L),PA(mg/L),BUN(umol/L),TBIL(umol/L),DBIL(umol/L),Time(H:m)],]",
        default=list, blank=True)
    bga = models.JSONField(
        "血气分析：[[PH,PO2(mmHg),PaCO2(mmHg),BE,HCO3-,SaO2,Time(H:m)],]", default=list, blank=True)

    # 检查：
    pvh_ivh = models.JSONField(
        "脑室周围-脑室内出血：程度,单/双侧", default=dict, blank=True)  # 0.I度 1.II度 2.III度 3.IV度   0.单侧 1.双侧
    has_pvl = models.BooleanField(
        "脑室周围白质软化", default=False, blank=True)

    class Meta:
        verbose_name = "住院表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{str(self.case)} 第 {self.days} 天住院表"


class ChuyuanTable(models.Model):
    case = models.ForeignKey('Case', on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True)

    date_chuyuan = models.DateField("出院日期")
    days = models.PositiveSmallIntegerField("第几天")
    days_zhuyuan = models.PositiveSmallIntegerField("住院时间", help_text="单位：天")
    baby_ga = models.PositiveSmallIntegerField("新生儿校正胎龄", help_text="换算成总天数")
    baby_weight = models.PositiveSmallIntegerField(
        "出院当日体重", default=0, blank=True, help_text="整数，单位：克")
    baby_height = models.FloatField(
        "出院当日身长", default=0., blank=True, help_text="保留一位小数，单位：厘米")
    baby_head_circ = models.FloatField(
        "出院当日头围", default=0., blank=True, help_text="保留一位小数，单位：厘米")
    dena_120 = models.JSONField(
        "肠内营养是否达到120ml/kg/d", default=dict, blank=True)

    final = models.CharField("出院原因", max_length=50,
                             help_text="好转出院、转院、死亡、放弃治疗")

    # diagnosis_during_hospitalization_list = [
    #     ('0', '新生儿呼吸窘迫综合症'),
    #     ('1', '吸入性肺炎'),
    #     ('2', '湿肺'),
    #     ('3', '呼吸暂停'),
    #     ('4', '感染性肺炎'),
    #     ('5', '贫血'),
    #     ('6', '红细胞增多症'),
    #     ('7', '新生儿血型不合溶血'),
    #     ('8', '低血糖症'),
    #     ('9', '高血糖症'),
    #     ('10', '新生儿高胆红素血症/病理性黄疸'),
    #     ('11', '先天性心脏病（动脉导管未闭，房间和缺损，室间隔缺损）'),
    #     ('12', '坏死性小肠结肠炎'),
    #     ('13', '喂养不耐受'),
    #     ('14', '早发型败血症'),
    #     ('15', '晚发型败血症'),
    #     ('16', '新生儿感染'),
    #     ('17', '脑膜炎'),
    #     ('18', 'more'),
    # ]
    diagnosis = models.JSONField(
        "住院期间诊断", default=list, blank=True)

    # infection_types_list = [  # 感染类别，‘宫内感染’和‘院内感染’的选项
    #     ('0', '革兰阳性球菌'),
    #     ('1', '凝固酶阴性葡萄球菌'),
    #     ('2', '革兰阴性杆菌'),
    #     ('3', '真菌'),
    #     ('4', '病毒'),
    # ]
    intrauterine_infection = models.JSONField(
        "宫内感染", default=list, blank=True)

    nosocomial_infection = models.JSONField(
        "院内感染", default=list, blank=True)

    # 住院期间治疗：

    tracheal_intubation = models.JSONField(
        "生后是否气管插管", default=dict, blank=True)

    noninvasive_ventilation = models.JSONField(
        "是否无创通气", default=dict, blank=True)

    ps_treatment = models.JSONField(
        "生后是否肺表面活性物质治疗", default=dict, blank=True)

    status_preps = models.JSONField(
        "肺表面活性物质首次使用前临床观察指标：心率(次/分),呼吸(次/分),血压-收缩压(mmHg),血压-舒张压(mmHg),SaO2(%)",
        default=dict, blank=True)

    # symptom_before_using_pulmonary_surfactant_list = [
    #     ('0', '三凹征'),
    #     ('1', '青紫'),
    #     ('2', '呻吟'),
    # ]
    symptom_preps = models.JSONField(
        "肺表面活性物质前有无以下症状", default=list, blank=True)

    # RDS_list = [
    #     ('0', 'I期'),
    #     ('1', 'II期'),
    #     ('2', 'III期'),
    #     ('3', 'IV期'),
    # ]
    rds_preps = models.JSONField(
        "肺表面活性物质前胸片有无RDS表现", default=list, blank=True)
    rds_afterps = models.JSONField(
        "给药后胸片RDS改善情况:I期,II期,III期,IV期", default=list, blank=True)

    anti_infection = models.JSONField(
        "住院期间是否抗感染治疗", default=list, blank=True)
    # antibiotic_list = [
    #     ('0', '青霉素'),
    #     ('1', '阿莫西林/克拉维酸钾'),
    #     ('2', '哌拉西林/他唑巴坦'),
    #     ('3', '头孢他啶'),
    #     ('4', '头孢吡肟'),
    #     ('5', '头孢曲松'),
    #     ('6', '头孢哌酮/舒巴坦'),
    #     ('7', '美洛培南'),
    #     ('8', '万古霉素'),
    #     ('9', '利奈唑胺'),
    #     ('10', '氟康唑'),
    #     ('11', '阿奇霉素'),
    #     ('12', '其他'),
    # ]

    phototherapy = models.JSONField(
        "住院期间是否光疗", default=dict, blank=True)

    rbc_transfusion = models.JSONField(
        "住院期间是否输红细胞", default=dict, blank=True)

    class Meta:
        verbose_name = "出院表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{str(self.case)} 第 {self.days} 天出院表"


class LowRuyuanTable(models.Model):
    case = models.ForeignKey('Case', on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True)

    date_ruyuan = models.DateField("入院日期")  # 待保留，和时间轴相关
    mom_age = models.PositiveSmallIntegerField("母亲年龄")
    preg_num = models.PositiveSmallIntegerField("母亲孕次")
    part_num = models.PositiveSmallIntegerField("母亲产次")
    fetus_num = models.CharField("此次妊娠胎数", max_length=10, help_text="单胎、双胎、多胎")
    has_full_pi = models.BooleanField("孕期是否完整产检", default=False, blank=True)
    has_used_gc = models.BooleanField(
        "产前是否足量足疗程应用糖皮质激素促胎肺成熟", default=False, blank=True)

    # ENUM_COMPLICATIONS = [
    #     (0, '妊娠期糖尿病'),
    #     (1, '妊娠期高血压'),
    #     (2, '慢性高血压'),
    #     (3, '子痫前期'),
    #     (4, '子痫'),
    #     (5, '胎膜早破'),
    #     (6, '胎盘早剥'),
    #     (7, '前置胎盘'),
    #     (8, '免疫性疾病（包括系统性红斑狼疮，干燥综合征等结缔组织病）'),
    #     (9, '绒毛膜羊膜炎'),
    #     (10, '其他'),
    # ]
    complications = models.JSONField("合并症", default=list, blank=True)

    # ENUM_DELIVERY_METHODS = [
    #     (0, '经阴道顺产'),
    #     (1, '经阴道产钳或胎头吸引助产'),
    #     (2, '剖宫产'),
    # ]
    delivery_method = models.CharField("分娩方式", max_length=254)
    date_born = models.DateTimeField("新生儿出生时间")  # 年月日时分

    # ENUM_GENDER = [
    #     (0, '男'),
    #     (1, '女'),
    # ]
    baby_gender = models.CharField("新生儿性别", max_length=10)
    baby_ga = models.PositiveSmallIntegerField("新生儿出生胎龄")  # 周天 转化成总天数
    baby_weight = models.PositiveSmallIntegerField("新生儿出生体重")  # 整数，单位：克
    baby_height = models.FloatField("新生儿出生身长")  # 保留一位小数，单位：厘米
    baby_head_circ = models.FloatField("新生儿出生头围")  # 保留一位小数，单位：厘米

    apgar_1min = models.PositiveSmallIntegerField(
        "阿氏评分（1分钟）", default=0, blank=True)  # 0-10整数
    apgar_5mins = models.PositiveSmallIntegerField(
        "阿氏评分（5分钟）", default=0, blank=True)  # 0-10整数
    apgar_10mins = models.PositiveSmallIntegerField(
        "阿氏评分（10分钟）", default=0, blank=True)  # 0-10整数

    # 如果‘是’的话就要填‘resuscitation_rescue_measures’
    has_rescue = models.BooleanField("是否有产房内复苏抢救", default=False, blank=True)

    # ENUM_RESCUE_METHODS = [
    #     (0, '常压给氧'),
    #     (1, '面罩正压通气'),
    #     (2, '气管插管'),
    #     (3, '胸外按压'),
    #     (4, '肾上腺素'),
    # ]
    rescues = models.JSONField("抢救措施", default=list, blank=True)

    # 保留一位小数，单位：摄氏度
    body_temperature = models.FloatField("入室体温", default=0., blank=True)

    # 主要新增内容-相应增加前端form表单内容：
    # ENUM_RESP_SUPPORT = [
    #     (0, '无'),
    #     (1, '吸氧'),
    #     (2, '面罩正压通气'),
    #     (3, '气管插管正压通气'),
    #     (4, '有创转运呼吸机'),
    #     (5, '其他'),
    # ]
    resp_support = models.JSONField("转运过程呼吸支持情况", default=list, blank=True)

    # 入室第一个血气分析结果 使用增加方式填写
    #bga = models.JSONField("血气分析：[[PH,PO2(mmHg),PaCO2(mmHg),BE,HCO3-,SaO2,Time(H:m)],]", default=list, blank=True)
    PH = models.DecimalField("PH", max_digits=10, decimal_places=3)
    BE = models.FloatField("BE")
    PCO2 = models.PositiveSmallIntegerField("PCO2(mmHg)")  # 整数
    PO2 = models.PositiveSmallIntegerField("PO2(mmHg)")  # 整数

    enter_NICU = models.PositiveSmallIntegerField("从出生到入NICU时间")  # 整数 分钟

    class Meta:
        verbose_name = "极低_入院表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{str(self.case)} 第 {self.days} 天入院表"


class LowZhuyuanTable(models.Model):
    case = models.ForeignKey('Case', on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True, null=True)
    date_zhuyuan = models.DateField("住院日期", null=True)  # 因业务需求，可以基本参数可以不填
    days = models.PositiveSmallIntegerField("第几天", null=True)
    baby_ga = models.PositiveSmallIntegerField("新生儿校正胎龄", null=True)  # 周天 转化成总天数
    baby_weight = models.PositiveSmallIntegerField(
       "今日体重", blank=True, null=True)  # 整数，单位：克
    baby_height = models.FloatField(
       "今日身长",  blank=True, null=True)  # 保留一位小数，单位：厘米
    baby_head_circ = models.FloatField(
       "今日头围", blank=True, null=True)  # 保留一位小数，单位：厘米
    # 以上基本信息必须保留,因住院采集列表中需要展示!

    # 肠内营养： 不填项目默认为“0”
    breast_milk_day = models.PositiveSmallIntegerField("开始母乳喂养天数")  # 多少天,整数
    milk_amount = models.CharField("开始添加母乳强化剂时奶量", max_length=50, null=True)
    # milk_amount = models.IntegerField(null=True, blank=True, default=None,
    #                                   verbose_name="若母乳喂养,开始添加母乳强化剂时奶量（ml/kg/d）")  # 前端拿到na需要如何显示?
    breast_enhancer_day = models.PositiveSmallIntegerField("开始母乳强化为生后第几天")  # 多少天,整数
    breast_milk_proportion = models.FloatField(
        "母乳喂养占住院期间肠内营养时间比例（母乳喂养天数/肠内营养天数）", default=0.,
        blank=True)  # 前端给出计算提示:母乳喂养天数/肠内营养天数
    fasting_num = models.PositiveSmallIntegerField("住院期间禁食次数")  # 整数 单位:次
    # fasting_reason = [
    #     ('0', '喂养不耐受'),
    #     ('1', '坏死性小肠结肠炎或可疑坏死性小肠结肠炎'),
    #     ('2', '腹胀或吐奶，但未达喂养不耐受诊断'),
    #     ('3', '其他'),
    # ]
    fasting_reason = models.JSONField(
        "禁食原因", default=list, blank=True)  # 多选可填入其他
    regain_weight_day = models.PositiveSmallIntegerField("恢复出生体重时间天数")  # 多少天,整数
    start_oral_feeding_day = models.PositiveSmallIntegerField("开始尝试经口喂养时间")  # 多少天,整数
    corrected_age_week = models.PositiveSmallIntegerField("校正胎龄周数")  # 多少周 整数   有争议, 表达方式和下一个校正周什么意思? 2
    corrected_age_day =  models.PositiveSmallIntegerField("校正胎龄天数", default=0)  # 2024.5.16增加天增加corrected_age_day住院表单中，开始尝试经口喂养时间，校正胎龄只能填个位数，需设置可以填两位的整数，后面增加天（也为整数）。完全经口喂养时间，问题相同。
    com_oral_feeding_day = models.PositiveSmallIntegerField("完全经口喂养时间：生后第几天")  # 多少天,整数
    corrected_week = models.PositiveSmallIntegerField("校正周数")  # 多少周 整数   有争议,需要讨论
    corrected_day = models.PositiveSmallIntegerField("校正天数", default=0)  # 2024.5.16增加完全经口喂养时间，问题相同。
    e_nutrition_120_day = models.PositiveSmallIntegerField("肠内营养达120ml/kg/d的日龄")  # 多少天,整数
    full_e_nutrition_day = models.PositiveSmallIntegerField(
        "达到足量肠内营养时间天数:")  # 多少天,整数 提示:（足量喂养定义为肠内喂养量量达到150ml/kg/d并持续3天及以上）
    milk_yield_7day = models.PositiveSmallIntegerField("第7天奶量")  # 整数 单位:ml/kg/d
    milk_yield_14day = models.PositiveSmallIntegerField("第14天奶量")  # 整数 单位:ml/kg/d
    milk_yield_21day = models.PositiveSmallIntegerField("第21天奶量")  # 整数 单位:ml/kg/d
    milk_yield_28day = models.PositiveSmallIntegerField("第28天奶量")  # 整数 单位:ml/kg/d
    start_iron_day = models.PositiveSmallIntegerField("开始补铁时间：生后第几天")  # 多少天,整数
    iron_amount = models.PositiveSmallIntegerField("补铁量")  # 整数 单位:mg/kg/d
    start_vitaminD_day = models.PositiveSmallIntegerField("开始补充维生素D时间：生后第几天")  # 多少天,整数
    vitaminD_amount = models.PositiveSmallIntegerField("补充维生素D量")  # 整数 单位:单位/d
    H25_vitaminD_level = models.PositiveSmallIntegerField("25羟维生素D水平")  # 整数 单位:ng/ml
    H25_vitaminD_level_checkday = models.PositiveSmallIntegerField("25羟维生素D水平为生后第x天", null=True)  # 整数 天 2024.5.16增加
    start_phosphorus_day = models.PositiveSmallIntegerField("开始口服补磷时间：生后第几天")  # 多少天,整数
    phosphorus_amount = models.PositiveSmallIntegerField("口服补磷量")  # 整数 单位:mg/kg/d
    weight_gain_rate = models.CharField("住院期间体重增长速度", max_length=50,
                                        help_text="0.<10g/kg/d 1.10-15g/kg/d度 2.15-20g/kg/d 3.＞20g/kg/d")  # 前端设置选项单选
    # 肠外营养： 不填项目默认为“0”
    # start_pare_nutrition = models.PositiveSmallIntegerField("入NICU开始肠外营养支持时间：生后多少小时")  # 小时
    # 2024.5.16改为入NICU开始肠外营养支持时间的单位为“小时”，数值可以填保留一位小数的数字或NA。
    start_pare_nutrition = models.CharField("入NICU开始肠外营养支持时间：生后多少小时", max_length=50, null=True)
    # pare_nutrition_day = models.PositiveSmallIntegerField("肠外营养使用时间，共")  # 整数 天
    # 2024.5.16改为肠外营养使用时间，共，数值可以填整数字或NA。
    pare_nutrition_day = models.CharField("肠外营养使用时间，共", max_length=50, null=True)
    has_diagnosis_chole = models.BooleanField("住院期间是否诊断肠外营养相关胆汁淤积", default=False, blank=True)

    # 营养代谢性相关评估
    alp_max_num = models.PositiveSmallIntegerField("住院期间碱性磷酸酶（ALP）最高值")  # 整数 U/L
    tba_max_num = models.FloatField("住院期间总胆汁酸（TBA）最高值")  # 保留一位小数 umol/L
    ca_min_num = models.FloatField("住院期间血钙（Ca）最低值")  # 保留一位小数 mmol/L
    p_min_num = models.FloatField("住院期间血磷（P）最低值")  # 保留2位小数 mmol/L

    # 感染
    has_E_onset_sepsis = models.BooleanField("是否诊断早发型败血症？", default=False, blank=True)
    # ENUM_E_ONSET_SEPSIS_PATHOGEN = [
    #     (0, '革兰阳性球菌'),
    #     (1, '凝固酶阴性葡萄球菌'),
    #     (2, '革兰阴性杆菌'),
    #     (3, '真菌'),
    #     (4, '病毒'),
    #     (5, '其他'),
    # ]
    E_onset_sepsis_pathogen = models.JSONField("早发型败血症病原体", default=list, blank=True)  # 下拉可多选
    has_L_onset_sepsis = models.BooleanField("是否诊断晚发型败血症？", default=False, blank=True)
    # ENUM_L_ONSET_SEPSIS_PATHOGEN = [
    #     (0, '革兰阳性球菌'),
    #     (1, '凝固酶阴性葡萄球菌'),
    #     (2, '革兰阴性杆菌'),
    #     (3, '真菌'),
    #     (4, '病毒'),
    #     (5, '其他'),
    # ]
    L_onset_sepsis_pathogen = models.JSONField("晚发型败血症病原体", default=list, blank=True)  # 下拉可多选
    blood_culture_ratio = models.FloatField("抗生素前抽取血培养比例（即抽取血培养次数/感染使用抗生素疗程数）")  # 保留一位小数 %
    has_catheter_infection = models.BooleanField("晚发型败血症是否为导管相关感染？", default=False, blank=True)
    has_VAP = models.BooleanField("是否诊断呼吸机相关肺炎？", default=False, blank=True)
    antibiotic_time_proportion = models.FloatField(
        "抗生素使用总时间占住院时间百分比（即抗生素使用时间/总住院时间）")  # 保留一位小数 %

    # 呼吸循环系统治疗
    # ENUM_RESP_SUPPORT_TYPE = [
    #     (0, '已出院'),
    #     (1, '低流量吸氧'),
    #     (2, '高流量吸氧'),
    #     (3, '无创通气'),
    #     (4, '有创通气'),
    # ]
    # 后两个多一个0,'已出院'   整合到一起吧
    resp_support_type_3day = models.CharField("生后第3天呼吸支持类型", max_length=50,
                                              help_text="自主呼吸，无呼吸支持、高低流量吸氧、有无创通气")
    resp_support_type_7day = models.CharField("生后第7天呼吸支持类型", max_length=50,
                                              help_text="自主呼吸，无呼吸支持、高低流量吸氧、有无创通气")
    resp_support_type_28day = models.CharField("生后第28天呼吸支持类型", max_length=50,
                                               help_text="自主呼吸，无呼吸支持、高低流量吸氧、有无创通气")
    resp_support_type_36week = models.CharField("校正胎龄36周呼吸支持类型", max_length=50,
                                                help_text="已出院、自主呼吸，无呼吸支持、高低流量吸氧、有无创通气")
    rbc_transfusion = models.JSONField(
        "住院期间是否输红细胞", default=dict, blank=True)  # 用一个字典去存是否有、有几次、输送总量？
    ##新增字段
    rbc_num = models.PositiveSmallIntegerField("共输红细胞次数", default=0)  # 整数
    rbc_capacity = models.FloatField("共输红细胞ml/kg" ,default=0)  # 保留2位小数 ml/kg
    class Meta:
        verbose_name = "极低_住院表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{str(self.case)} 第 {self.days} 天住院表"


class LowChuyuanTable(models.Model):
    case = models.ForeignKey('Case', on_delete=models.CASCADE)
    date_created = models.DateTimeField("创建时间", auto_now_add=True)

    date_chuyuan = models.DateField("出院日期")
    days = models.PositiveSmallIntegerField("第几天", default=0)
    #days_zhuyuan = models.PositiveSmallIntegerField("住院时间", help_text="单位：天")
    baby_ga = models.PositiveSmallIntegerField("新生儿校正胎龄", help_text="换算成总天数", null=True)
    baby_weight = models.PositiveSmallIntegerField(
        "出院当日体重", default=0, blank=True, help_text="整数，单位：克")
    baby_height = models.FloatField(
        "出院当日身长", default=0., blank=True, help_text="保留一位小数，单位：厘米")
    baby_head_circ = models.FloatField(
        "出院当日头围", default=0., blank=True, help_text="保留一位小数，单位：厘米")
    # ENUM_RESP_SUPPORT_TYPE = [
    #     (0, '无'),
    #     (1, '低流量吸氧'),
    #     (2, '高流量吸氧'),
    #     (3, '无创呼吸支持'),
    #     (4, '气管插管呼吸支持'),
    # ] 下拉框、单选-默认无
    resp_support_type_3day = models.CharField("出院时是否呼吸支持", max_length=50,
                                              help_text="自主呼吸，无呼吸支持、高低流量吸氧、有无创通气")
    final = models.CharField("出院原因", max_length=50,
                             help_text="医嘱出院、转院、死亡、放弃治疗")
    # diagnosis_during_hospitalization_list = [
    #     ('0', '新生儿呼吸窘迫综合症'),
    #     ('1', '吸入性肺炎'),
    #     ('2', '湿肺'),
    #     ('3', '早产儿呼吸暂停'),
    #     ('4', '支气管肺发育不良'),
    #     ('5', '感染性肺炎'),
    #     ('6', '贫血'),
    #     ('7', '低血糖症'),
    #     ('8', '高血糖症'),
    #     ('9', '动脉导管未闭 未分开'),
    #     ('10', '房间和缺损  未分开'),
    #     ('11', '室间隔缺损'),
    #     ('12', '坏死性小肠结肠炎'),
    #     ('13', '喂养不耐受'),
    #     ('14', '早发型败血症'),
    #     ('15', '新生儿感染'),
    #     ('16', '脑膜炎'),
    #     ('17', '代谢性骨病'),
    #     ('18', '脑室内出血'),
    #     ('19', '脑室周围白质软化'),
    #     ('20', '早产儿视网膜病'),
    # ]
    diagnosis = models.JSONField(
        "住院期间主要诊断", default=list, blank=True)

    class Meta:
        verbose_name = "极低_出院表"
        verbose_name_plural = verbose_name

    def __str__(self):
        return f"{str(self.case)} 第 {self.days} 天出院表"
