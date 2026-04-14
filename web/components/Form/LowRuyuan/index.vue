<template>
  <a-form :form="form" @submit.prevent="onSubmit" autocomplete="off" layout="vertical">
    <a-form-item label="入院日期">
      <a-date-picker
        v-decorator="[
          'date_ruyuan',
          {
            initialValue: $moment(),
            rules: [{ required: true, message: '请选择入院日期！' }],
          },
        ]"
      />
    </a-form-item>

    <a-form-item label="母亲年龄">
      <a-input-number
        v-decorator="[
          'mom_age',
          {
            rules: [
              { required: true, message: '请输入母亲年龄！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
        :min="1"
        :max="99"
      />岁
    </a-form-item>

    <a-form-item label="母亲孕次">
      <a-input-number
        v-decorator="[
          'preg_num',
          {
            rules: [
              { required: true, message: '请输入母亲孕次！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
        :min="1"
        :max="20"
      />次
    </a-form-item>

    <a-form-item label="母亲产次">
      <a-input-number
        v-decorator="[
          'part_num',
          {
            rules: [
              { required: true, message: '请输入母亲产次！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
        :min="0"
        :max="20"
      />次
    </a-form-item>

    <a-form-item label="此次妊娠胎数">
      <a-radio-group v-decorator="['fetus_num', { initialValue: options.fetus_num[0] }]">
        <a-radio v-for="item in options.fetus_num" :key="item" :value="item">{{ item }}</a-radio>
      </a-radio-group>
    </a-form-item>

    <a-form-item label="孕期是否完整产检" required>
      <a-switch
        v-decorator="[
          'has_full_pi',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item label="产前是否足量足疗程应用糖皮质激素促胎肺成熟" required>
      <a-switch
        v-decorator="[
          'has_used_gc',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item label="合并症">
      <a-select
        v-decorator="['complications', { initialValue: [] }]"
        mode="tags"
        placeholder="请选择或输入其他病症名称"
      >
        <a-select-option v-for="item in options.complications" :key="item" :value="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="分娩方式">
      <a-radio-group
        v-decorator="[
          'delivery_method',
          {
            initialValue: options.delivery_method[0],
          },
        ]"
      >
        <a-radio v-for="item in options.delivery_method" :key="item" :value="item">{{ item }}</a-radio>
      </a-radio-group>
    </a-form-item>

    <a-form-item label="新生儿出生时间">
      <a-date-picker
        v-decorator="['date_born', { initialValue: $moment() }]"
        :show-time="{ format: 'HH:mm' }"
        format="YYYY-MM-DD HH:mm"
      />
    </a-form-item>

    <a-form-item label="新生儿性别">
      <a-radio-group v-decorator="['baby_gender', { initialValue: options.baby_gender[0] }]">
        <a-radio v-for="item in options.baby_gender" :key="item" :value="item">{{ item }}</a-radio>
      </a-radio-group>
    </a-form-item>

    <a-form-item class="pb-0 mb-0" label="新生儿出生胎龄" required>
      <a-form-item class="d-inline-block" style="width: 130px;">
        <a-input-number
          v-decorator="[
            'baby_ga_week',
            {
              rules: [
                { required: true, message: '请输入胎龄周数！' },
                { type: 'integer', message: '请输入整数！' },
              ],
            },
          ]"
          :min="20"
          :max="60"
        />周
      </a-form-item>

      <a-form-item class="d-inline-block" style="width: 130px;">
        <a-input-number
          v-decorator="[
            'baby_ga_day',
            {
              rules: [
                { required: true, message: '请输入胎龄天数！' },
                { type: 'integer', message: '请输入整数！' }
              ]
            }
          ]"
          :min="0"
          :max="6"
        />天
      </a-form-item>
    </a-form-item>

    <a-form-item label="新生儿出生体重">
      <a-input-number
        v-decorator="[
          'baby_weight',
          {
            rules: [
              { required: true, message: '请输入出生体重！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />g
    </a-form-item>

    <a-form-item label="新生儿出生身长">
      <a-input-number
        v-decorator="[
          'baby_height',
          {
            rules: [
              { required: true, message: '请输入出生身长！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />cm
    </a-form-item>

    <a-form-item label="新生儿出生头围">
      <a-input-number
        v-decorator="[
          'baby_head_circ',
          {
            rules: [
              { required: true, message: '请输入出生头围！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />cm
    </a-form-item>

    <a-form-item label="阿氏评分(1分钟)" required>
      <a-slider
        v-decorator="['apgar_1min', { initialValue: 0 }]"
        :marks="{ 0: '0', 2: '2', 4: '4', 6: '6', 8: '8', 10: '10' }"
        :max="10"
      />
    </a-form-item>

    <a-form-item label="阿氏评分(5分钟)" required>
      <a-slider
        v-decorator="['apgar_5mins', { initialValue: 0 }]"
        :marks="{ 0: '0', 2: '2', 4: '4', 6: '6', 8: '8', 10: '10' }"
        :max="10"
      />
    </a-form-item>

    <a-form-item label="阿氏评分(10分钟)" required>
      <a-slider
        v-decorator="['apgar_10mins', { initialValue: 0 }]"
        :marks="{ 0: '0', 2: '2', 4: '4', 6: '6', 8: '8', 10: '10' }"
        :max="10"
      />
    </a-form-item>

    <a-form-item required>
      <span class="text-wrap" slot="label">是否有产房内复苏抢救</span>
      <a-switch
        v-decorator="[
          'has_rescue',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        @change="form.resetFields(['rescues'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('has_rescue')" label="抢救措施">
      <a-select
        v-decorator="[
          'rescues',
          {
            initialValue: [],
          },
        ]"
        mode="tags"
        placeholder="请选择或输入其他抢救措施"
      >
        <a-select-option v-for="item in options.rescues_method" :key="item" :value="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="转运过程呼吸支持情况">
      <a-select
          v-decorator="['resp_support', { initialValue: [] }]"
          mode="tags"
          placeholder="请选择或输入其他方式名称"
      >
        <a-select-option v-for="item in options.respsupport" :key="item" :value="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="入室体温">
      <a-input-number
        v-decorator="[
          'body_temperature',
          {
            rules: [
              { required: true, message: '请输入体温！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="30"
        :max="45"
      />℃
    </a-form-item>

    <h5 class="mb-3">入室第一个血气分析结果</h5>
    <a-form-item label="PH">
      <a-input-number
          v-decorator="[
      'PH',
      {
        initialValue: 0,
        rules: [
          { required: true, message: '请输入PH！' },
          { pattern: /^\d+(\.\d+)?$/, message: '请输入数字！' },
        ],
      },
    ]"
          :min="0"
          :step="0.001"
      />
    </a-form-item>


    <a-form-item label="BE">
      <a-input-number
          v-decorator="[
      'BE',
      {
        rules: [
          { required: true, message: '请输入BE！' },
          { type: 'number', message: '请输入数字！' },
        ],
      },
    ]"
          :allow-negative="true"
      />mmol/L
    </a-form-item>

    <a-form-item label="PCO2">
      <a-input-number
          v-decorator="[
          'PCO2',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入PCO2！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
          :min="0"
      />mmHg
    </a-form-item>

    <a-form-item label="PO2">
      <a-input-number
          v-decorator="[
          'PO2',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入PO2！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
          :min="0"
      />mmHg
    </a-form-item>

    <a-form-item label="从出生到入NICU时间">
      <a-input-number
        v-decorator="[
          'enter_NICU',
          {
            rules: [
              { required: true, message: '请输入时间！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />分钟
    </a-form-item>


    <a-form-item>
      <a-button class="me-2 mb-2" type="primary" html-type="submit">保存</a-button>
      <a-button @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </a-form-item>
  </a-form>
</template>

<script>
const options = {
  fetus_num: ['单胎', '双胎', '多胎'],
  respsupport:[
    "无",
    "吸氧",
    "面罩正压通气",
    "气管插管正压通气",
    "有创转运呼吸机",
  ],
  complications: [
    "妊娠期糖尿病",
    "妊娠期高血压",
    "慢性高血压",
    "子痫前期",
    "子痫",
    "胎膜早破",
    "胎盘早剥",
    "前置胎盘",
    "免疫性疾病（包括系统性红斑狼疮，干燥综合征等结缔组织病）",
    "绒毛膜羊膜炎",
  ],
  delivery_method: [
    "经阴道顺产",
    "经阴道产钳或胎头吸引助产",
    "剖宫产",
  ],
  baby_gender: ["男", "女"],
  rescues_method: [
    "常压给氧",
    "面罩正压通气",
    "气管插管",
    "胸外按压",
    "肾上腺素",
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
    }
  },

  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_ruyuan' })
  },

  methods: {
    onSubmit(e) {
      this.form.validateFields((err, values) => {
        if (err) {
          this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
          return
        }

        // 数据处理
        values.case_id = this.$route.params.case_id
        values.date_ruyuan = values.date_ruyuan.format('YYYY-MM-DD')
        values.date_born = values.date_born.format('YYYY-MM-DD HH:mm')
        values.baby_ga = this.calGa(values.baby_ga_week, values.baby_ga_day)

        if (this.pk) {
          this.$message.loading({ content: '更新入院表中...', key: 'reqKey' })
          this.$api.case.lowruyuan.update(this.pk, values).then(
            (value) => {
              this.$message.success({ content: '更新入院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({ content: '更新入院表失败!', key: 'reqKey' })
            }
          )
        } else {
          this.$message.loading({ content: '添加入院表中...', key: 'reqKey' })
          console.log(values)
          this.$api.case.lowruyuan.create(values).then(
            (value) => {
              this.$message.success({ content: '添加入院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              console.log(123123)
              console.log(reason)
              this.$message.error({ content: '添加入院表失败!', key: 'reqKey' })
            }
          )
        }
      })
    }
  },

  async fetch() {
    if (!this.pk) return

    this.$api.case.lowruyuan.findOne(this.pk).then(({ data }) => {
      data.date_ruyuan = this.$moment(data.date_ruyuan)
      data.date_born = this.$moment(data.date_born)
      data.baby_ga_day = this.calGaDay(data.baby_ga)
      data.baby_ga_week = this.calGaWeek(data.baby_ga)

      this.form.setFieldsValue(data)
    })
  }
};
</script>

