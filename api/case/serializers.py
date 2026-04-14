from rest_framework import serializers

from .models import Case, ChuyuanTable, RuyuanTable, ZhuyuanTable, LowRuyuanTable, LowZhuyuanTable, LowChuyuanTable


class CaseSerializer(serializers.ModelSerializer):
    hospital = serializers.CharField(source="hospital.name", read_only=True)
    hospital_id = serializers.IntegerField()

    user = serializers.CharField(source="user.full_name", read_only=True)
    user_id = serializers.IntegerField()

    class Meta:
        model = Case
        fields = '__all__'


class RuyuanTableSerializer(serializers.ModelSerializer):
    case = serializers.CharField(source="case.number", read_only=True)
    case_id = serializers.IntegerField()

    baby_ga_week = serializers.SerializerMethodField()
    baby_ga_day = serializers.SerializerMethodField()

    class Meta:
        model = RuyuanTable
        fields = '__all__'

    def get_baby_ga_week(self, obj):
        return obj.baby_ga // 7

    def get_baby_ga_day(self, obj):
        return obj.baby_ga % 7


class ZhuyuanTableSerializer(serializers.ModelSerializer):
    case = serializers.CharField(source="case.number", read_only=True)
    case_id = serializers.IntegerField()

    baby_ga_week = serializers.SerializerMethodField()
    baby_ga_day = serializers.SerializerMethodField()

    class Meta:
        model = ZhuyuanTable
        fields = '__all__'

    def get_baby_ga_week(self, obj):
        return obj.baby_ga // 7

    def get_baby_ga_day(self, obj):
        return obj.baby_ga % 7


class ChuyuanTableSerializer(serializers.ModelSerializer):
    case = serializers.CharField(source="case.number", read_only=True)
    case_id = serializers.IntegerField()

    baby_ga_week = serializers.SerializerMethodField()
    baby_ga_day = serializers.SerializerMethodField()

    class Meta:
        model = ChuyuanTable
        fields = '__all__'

    def get_baby_ga_week(self, obj):
        return obj.baby_ga // 7

    def get_baby_ga_day(self, obj):
        return obj.baby_ga % 7


class RuyuanTableShortField(serializers.RelatedField):
    def to_representation(self, value):
        return dict(
            id=value.id,
            type='ruyuan',
            key=f'ruyuan/{value.id}',
            datetime=value.date_ruyuan,
            days=1,
            baby_ga=value.baby_ga,
            baby_ga_week=value.baby_ga // 7,
            baby_ga_day=value.baby_ga % 7,
            baby_weight=value.baby_weight,
            baby_height=value.baby_height,
            baby_head_circ=value.baby_head_circ,
        )


class LowRuyuanTableShortField(serializers.RelatedField):
    def to_representation(self, value):
        return dict(
            id=value.id,
            type='lowruyuan',
            key=f'lowruyuan/{value.id}',
            datetime=value.date_ruyuan,
            days=1,
            baby_ga=value.baby_ga,
            baby_ga_week=value.baby_ga // 7,
            baby_ga_day=value.baby_ga % 7,
            baby_weight=value.baby_weight,
            baby_height=value.baby_height,
            baby_head_circ=value.baby_head_circ,
        )



class ZhuyuanTableShortField(serializers.RelatedField):
    def to_representation(self, value):
        return dict(
            id=value.id,
            type='zhuyuan',
            key=f'zhuyuan/{value.id}',
            datetime=value.date_zhuyuan,
            days=value.days,
            baby_ga=value.baby_ga,
            baby_ga_week=value.baby_ga // 7,
            baby_ga_day=value.baby_ga % 7,
            baby_weight=value.baby_weight,
            baby_height=value.baby_height,
            baby_head_circ=value.baby_head_circ,
        )


class LowZhuyuanTableShortField(serializers.RelatedField):
    def to_representation(self, value):
        return dict(
            id=value.id,
            type='lowzhuyuan',
            key=f'lowzhuyuan/{value.id}',
            datetime=value.date_zhuyuan,
            days=value.days,
            baby_ga=value.baby_ga,
            baby_ga_week=value.baby_ga // 7,
            baby_ga_day=value.baby_ga % 7,
            baby_weight=value.baby_weight,
            baby_height=value.baby_height,
            baby_head_circ=value.baby_head_circ,
        )



class ChuyuanTableShortField(serializers.RelatedField):
    def to_representation(self, value):
        return dict(
            id=value.id,
            type='chuyuan',
            key=f'chuyuan/{value.id}',
            datetime=value.date_chuyuan,
            days=value.days,
            baby_ga=value.baby_ga,
            baby_ga_week=value.baby_ga // 7,
            baby_ga_day=value.baby_ga % 7,
            baby_weight=value.baby_weight,
            baby_height=value.baby_height,
            baby_head_circ=value.baby_head_circ,
            final=value.final,
        )


class LowChuyuanTableShortField(serializers.RelatedField):
    def to_representation(self, value):
        return dict(
            id=value.id,
            type='lowchuyuan',
            key=f'lowchuyuan/{value.id}',
            datetime=value.date_chuyuan,
            days=value.days,
            baby_ga=value.baby_ga,
            baby_ga_week=value.baby_ga // 7,
            baby_ga_day=value.baby_ga % 7,
            baby_weight=value.baby_weight,
            baby_height=value.baby_height,
            baby_head_circ=value.baby_head_circ,
            final=value.final,
        )


class CaseTableSerializer(serializers.ModelSerializer):
    user = serializers.CharField(source="user.full_name", read_only=True)
    user_id = serializers.IntegerField()

    ruyuantable_set = RuyuanTableShortField(many=True, read_only=True)
    zhuyuantable_set = ZhuyuanTableShortField(many=True, read_only=True)
    chuyuantable_set = ChuyuanTableShortField(many=True, read_only=True)
    lowruyuantable_set = LowRuyuanTableShortField(many=True, read_only=True)
    lowzhuyuantable_set = LowZhuyuanTableShortField(many=True, read_only=True)
    lowchuyuantable_set = LowChuyuanTableShortField(many=True, read_only=True)
    class Meta:
        model = Case
        fields = ['user', 'user_id', 'date_created', 'ruyuantable_set',
                  'zhuyuantable_set', 'chuyuantable_set', 'lowruyuantable_set', 'lowzhuyuantable_set', 'lowchuyuantable_set']



#极低早产Table序列化2024.1.15新增 byLiuw
class LowRuyuanTableSerializer(serializers.ModelSerializer):
    case = serializers.CharField(source="case.number", read_only=True)
    case_id = serializers.IntegerField()
    baby_ga_week = serializers.SerializerMethodField()
    baby_ga_day = serializers.SerializerMethodField()

    class Meta:
        model = LowRuyuanTable
        fields = '__all__'

    def get_baby_ga_week(self, obj):
        return obj.baby_ga // 7

    def get_baby_ga_day(self, obj):
        return obj.baby_ga % 7

class LowZhuyuanTableSerializer(serializers.ModelSerializer):
    case = serializers.CharField(source="case.number", read_only=True)
    case_id = serializers.IntegerField()

    baby_ga_week = serializers.SerializerMethodField()
    baby_ga_day = serializers.SerializerMethodField()

    class Meta:
        model = LowZhuyuanTable
        fields = '__all__'

    def get_baby_ga_week(self, obj):
        return obj.baby_ga // 7

    def get_baby_ga_day(self, obj):
        return obj.baby_ga % 7


class LowChuyuanTableSerializer(serializers.ModelSerializer):
    case = serializers.CharField(source="case.number", read_only=True)
    case_id = serializers.IntegerField()

    baby_ga_week = serializers.SerializerMethodField()
    baby_ga_day = serializers.SerializerMethodField()

    class Meta:
        model = LowChuyuanTable
        fields = '__all__'

    def get_baby_ga_week(self, obj):
        return obj.baby_ga // 7

    def get_baby_ga_day(self, obj):
        return obj.baby_ga % 7

