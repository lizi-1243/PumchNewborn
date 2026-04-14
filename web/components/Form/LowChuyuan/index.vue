<template>
  <a-form :form="form" @submit.prevent="onSubmit" autocomplete="off" layout="vertical">
    <a-form-item label="出院日期">
      <a-date-picker
        v-decorator="[
          'date_chuyuan',
          {
            initialValue: $moment(),
            rules: [{ required: true, message: '请选择出院日期！' }],
          },
        ]"
      />
    </a-form-item>
    <a-form-item label="住院时间">
      <a-input-number
        v-decorator="[
          'days',
          {
            rules: [
              { required: true, message: '请输入天数！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
        :min="1"
        :max="99"
      />
      天
    </a-form-item>

<!--    <a-form-item class="pb-0 mb-0" label="新生儿校正胎龄" required>-->
<!--      <a-form-item class="d-inline-block" style="width: 130px;">-->
<!--        <a-input-number-->
<!--          v-decorator="[-->
<!--            'baby_ga_week',-->
<!--            {-->
<!--              rules: [-->
<!--                { required: true, message: '请输入胎龄周数！' },-->
<!--                { type: 'integer', message: '请输入整数！' },-->
<!--              ],-->
<!--            },-->
<!--          ]"-->
<!--          :min="20"-->
<!--          :max="60"-->
<!--        />周-->
<!--      </a-form-item>-->

<!--      <a-form-item class="d-inline-block" style="width: 130px;">-->
<!--        <a-input-number-->
<!--          v-decorator="[-->
<!--            'baby_ga_day',-->
<!--            {-->
<!--              rules: [-->
<!--                { required: true, message: '请输入胎龄天数！' },-->
<!--                { type: 'integer', message: '请输入整数！' }-->
<!--              ]-->
<!--            }-->
<!--          ]"-->
<!--          :min="0"-->
<!--          :max="6"-->
<!--        />天-->
<!--      </a-form-item>-->
<!--    </a-form-item>-->

    <a-form-item label="出院当日体重">
      <a-input-number
        v-decorator="[
          'baby_weight',
          {
            rules: [
              { required: true, message: '请输入体重！' },
              { type: 'integer', message: '请输入整数！' }
            ]
          }
        ]"
        :min="0"
      />g
    </a-form-item>

    <a-form-item label="出院当日身长">
      <a-input-number
        v-decorator="[
          'baby_height',
          {
            rules: [
              { required: true, message: '请输入身长！' },
              { type: 'number', message: '请输入数字！' }
            ]
          }
        ]"
        :min="0"
      />cm
    </a-form-item>

    <a-form-item label="出院当日头围">
      <a-input-number
        v-decorator="[
          'baby_head_circ',
          {
            rules: [
              { required: true, message: '请输入头围！' },
              { type: 'number', message: '请输入数字！' }
            ]
          }
        ]"
        :min="0"
      />cm
    </a-form-item>


    <a-form-item label="出院时是否呼吸支持？">
      <a-select
        mode="default"
        v-decorator="[
          'resp_support_type_3day',
          {
            initialValue: []
          }
        ]"
        placeholder="请选择"
        style="width: 350px"
      >
        <a-select-option class="text-wrap" v-for="item in options.resp_support_type_3day" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>
    <a-form-item label="出院原因">
      <a-select
        mode="default"
        v-decorator="[
          'final',
          {
            initialValue: []
          }
        ]"
        placeholder=""
        style="width: 350px"
      >
        <a-select-option class="text-wrap" v-for="item in options.final" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="住院期间主要诊断">
      <a-select
        mode="tags"
        v-decorator="[
          'diagnosis',
          {
            initialValue: []
          }
        ]"
        placeholder=""
        style="width: 350px"
      >
        <a-select-option class="text-wrap" v-for="item in options.diagnosis" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>



    <a-form-item :wrapper-col="{ span: 12, offset: 5 }">
      <a-button type="primary" html-type="submit">保存</a-button>
      <a-button class="ms-5" @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </a-form-item>
  </a-form>
</template>

<script>

const options = {
  final: [
    '医嘱出院',
    '转院',
    '死亡',
    '放弃治疗',
  ],
  diagnosis: [
    '新生儿呼吸窘迫综合症',
    '吸入性肺炎',
    '湿肺',
    '早产儿呼吸暂停',
    '支气管肺发育不良',
    '感染性肺炎',
    '贫血',
    '低血糖症',
    '高血糖症',
    '动脉导管未闭',
    '房间和缺损',
    '室间隔缺损',
    '坏死性小肠结肠炎',
    '喂养不耐受',
    '新生儿感染',
    '脑膜炎',
    '代谢性骨病',
    '脑室内出血',
    '脑室周围白质软化',
    '早产儿视网膜病',
    '其他'
  ],
  resp_support_type_3day: [
    '无',
    '低流量吸氧',
    '高流量吸氧',
    '无创呼吸支持',
    '气管插管呼吸支持'
  ],

}

import { gaMixin } from "assets/js/mixin"

export default {
  mixins: [gaMixin],

  props: {
    pk: [String, Number],
  },

  data() {
    return {
      options,

      visibles: {
        anti_infection: false,
      },
    };
  },

  beforeCreate() {
    this.form = this.$form.createForm(this);

    this.form.getFieldDecorator('anti_infection', { initialValue: [], preserve: true });

  },

  methods: {
    // 移除不定项中的某一项
    remove(key, index) {
      var field = this.form.getFieldValue(key)

      var fieldNext = {}
      fieldNext[key] = field.filter(item => item !== index)

      this.form.setFieldsValue(fieldNext)
    },

    collection(fieldKey, values) {
      var field = this.form.getFieldValue(fieldKey)

      var fieldNext = {}
      fieldNext[fieldKey] = field.concat(values)

      this.form.setFieldsValue(fieldNext)
    },

    onSubmit(e) {
      console.log(11213)
      this.form.validateFields((err, values) => {
        console.log(values)
        if (err) {
          this.$message.error({ content: '校验失败，请重新检查表单！' })
          return
        }

        // 数据处理
        values.case_id = this.$route.params.case_id
        values.date_chuyuan = values.date_chuyuan.format('YYYY-MM-DD')
        //values.baby_ga = this.calGa(values.baby_ga_week, values.baby_ga_day)
        //2024.5.16修改 不需要设置校正胎龄 但是前端展示又必须要 所以设置为默认0
        values.baby_ga = 0

        if (this.pk) {
          this.$message.loading({ content: '更新出院表中...', key: 'reqKey' })
          this.$api.case.lowchuyuan.update(this.pk, values).then(
            (value) => {
              this.$message.success({ content: '更新出院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({ content: '更新出院表失败!', key: 'reqKey' })
            }
          )
        } else {
          console.log('添加极低出院表')

          this.$message.loading({ content: '添加出院表中...', key: 'reqKey' })
          this.$api.case.lowchuyuan.create(values).then(
            (value) => {
              this.$message.success({ content: '添加出院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({ content: '添加出院表失败!', key: 'reqKey' })
            }
          )
        }
      });
    }
  },

  async fetch() {
    if (!this.pk) return

    this.$api.case.lowchuyuan.findOne(this.pk).then(({ data }) => {
      data.date_chuyuan = this.$moment(data.date_chuyuan)
      data.baby_ga_day = this.calGaDay(data.baby_ga)
      data.baby_ga_week = this.calGaWeek(data.baby_ga)

      //data.dena_120_reached = data.dena_120.bool
      // data.dena_120_days = data.dena_120.days
      //
      // data.has_inin = data.intrauterine_infection.length ? true : false
      // data.has_noin = data.nosocomial_infection.length ? true : false
      //
      // //data.has_trin = data.tracheal_intubation.bool
      // data.trin_simv = data.tracheal_intubation.simv
      // data.trin_hfov = data.tracheal_intubation.hfov
      //
      // //data.has_nove = data.noninvasive_ventilation.bool
      // data.nove_ncpap = data.noninvasive_ventilation.ncpap
      // data.nove_bipap = data.noninvasive_ventilation.bipap
      // data.nove_nippv = data.noninvasive_ventilation.nippv
      //
      // //data.has_pstr = data.ps_treatment.bool
      //// data.pstr_1_time = data.ps_treatment[1].time
      // data.pstr_1_ges = data.ps_treatment[1].ges
      // data.pstr_1_kls = data.ps_treatment[1].kls
      // data.pstr_2_time = data.ps_treatment[2].time
      // data.pstr_2_ges = data.ps_treatment[2].ges
      // data.pstr_2_kls = data.ps_treatment[2].kls
      // data.pstr_3_time = data.ps_treatment[3].time
      // data.pstr_3_ges = data.ps_treatment[3].ges
      // data.pstr_3_kls = data.ps_treatment[3].kls
      //
      // data.status_preps_hr = data.status_preps.hr
      // data.status_preps_bre = data.status_preps.bre
      // data.status_preps_sp = data.status_preps.sp
      // data.status_preps_dp = data.status_preps.dp
      // data.status_preps_sao2 = data.status_preps.sao2
      //
      // //data.has_phototherapy = data.phototherapy.bool
      // data.phototherapy_days = data.phototherapy.days
      //
      // data.has_anti_infection = data.anti_infection.length ? true : false

      //data.has_rbc_transfusion = data.rbc_transfusion.bool
      //data.rbc_transfusion_nums = data.rbc_transfusion.nums
      //data.rbc_transfusion_total = data.rbc_transfusion.total

      this.form.setFieldsValue(data)
    })
  }
};
</script>
