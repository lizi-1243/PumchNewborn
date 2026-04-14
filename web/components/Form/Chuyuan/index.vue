<template>
  <a-form :form="form" @submit.prevent="onSubmit" autocomplete="off" layout="vertical">
    <a-form-item label="第几天">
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
    </a-form-item>

    <a-form-item class="pb-0 mb-0" label="新生儿校正胎龄" required>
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
              { type: 'integer', message: '请输入整数！' }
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
              { type: 'integer', message: '请输入整数！' }
            ]
          }
        ]"
        :min="0"
      />cm
    </a-form-item>

    <a-form-item label="肠内营养是否达120ml/kg/d" required>
      <a-switch
        v-decorator="[
          'dena_120_reached',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['dena_120_days'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('dena_120_reached')" label="肠内营养达120ml/kg/d的日龄">
      <a-input-number
        v-decorator="[
          'dena_120_days',
          {
            initialValue: 0,
            rules: [{ type: 'number', message: '请输入数字！' }]
          },
        ]"
        :min="0"
      />天
    </a-form-item>

    <a-form-item label="住院时间">
      <a-input-number
        v-decorator="[
          'days_zhuyuan',
          {
            rules: [
              { required: true, message: '请输入住院时间！' },
              { type: 'integer', message: '请输入整数！' }
            ]
          }
        ]"
        :min="1"
        :max="99"
      />天
    </a-form-item>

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

    <a-form-item label="出院原因" required>
      <a-select
        v-decorator="[
          'final',
          {
            initialValue: options.final[0]
          }
        ]"
        style="width: 200px;"
      >
        <a-select-option v-for="item in options.final" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="住院期间诊断">
      <a-select
        mode="tags"
        v-decorator="[
          'diagnosis',
          {
            initialValue: []
          }
        ]"
        placeholder="请选择或输入其他病症名称"
        style="width: 350px"
      >
        <a-select-option class="text-wrap" v-for="item in options.diagnosis" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="是否宫内感染" required>
      <a-switch
        v-decorator="[
          'has_inin',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['intrauterine_infection'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('has_inin')" label="宫内感染类型">
      <a-select
        mode="tags"
        v-decorator="[
        'intrauterine_infection',
        { initialValue: [] }]"
        style="width: 350px"
        placeholder="请选择或输入其他感染类型"
      >
        <a-select-option class="text-wrap" v-for="item in options.infections" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="是否院内感染" required>
      <a-switch
        v-decorator="[
          'has_noin',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['nosocomial_infection'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('has_noin')" label="院内感染类型">
      <a-select
        mode="tags"
        v-decorator="[
          'nosocomial_infection',
          {
            initialValue: []
          }
        ]"
        style="width: 350px"
        placeholder="请选择或输入其他感染类型"
      >
        <a-select-option class="text-wrap" v-for="item in options.infections" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="生后是否气管插管" required>
      <a-switch
        v-decorator="[
          'has_trin',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['trin_simv', 'trin_hfov'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <div v-show="form.getFieldValue('has_trin')">
      <a-form-item class="d-inline-block" label="SIMV" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'trin_simv',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />天
      </a-form-item>

      <a-form-item class="d-inline-block" label="HFOV" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'trin_hfov',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />天
      </a-form-item>
    </div>

    <a-form-item label="是否无创通气" required>
      <a-switch
        v-decorator="[
          'has_nove',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['nove_ncpap', 'nove_bipap', 'nove_nippv'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <div v-show="form.getFieldValue('has_nove')">
      <a-form-item class="d-inline-block" label="NCPAP" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'nove_ncpap',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />天
      </a-form-item>

      <a-form-item class="d-inline-block" label="BIPAP" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'nove_bipap',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />天
      </a-form-item>

      <a-form-item class="d-inline-block" label="NIPPV" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'nove_nippv',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />天
      </a-form-item>
    </div>

    <a-form-item label="生后是否肺表面活性物质治疗" required>
      <a-switch
        v-decorator="[
          'has_pstr',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields([
          'pstr_1_time', 'pstr_1_ges', 'pstr_1_kls',
          'pstr_2_time', 'pstr_2_ges', 'pstr_2_kls',
          'pstr_3_time', 'pstr_3_ges', 'pstr_3_kls'
        ])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <div v-show="form.getFieldValue('has_pstr')">
      <a-form-item class="d-inline-block" label="第一次" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_1_time',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />小时
      </a-form-item>

      <a-form-item class="d-inline-block" label="固尔苏" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_1_ges',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />mg/kg
      </a-form-item>

      <a-form-item class="d-inline-block" label="珂立苏" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_1_kls',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />mg/kg
      </a-form-item>
    </div>

    <div v-show="form.getFieldValue('has_pstr')">
      <a-form-item class="d-inline-block" label="第二次" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_2_time',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />小时
      </a-form-item>

      <a-form-item class="d-inline-block" label="固尔苏" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_2_ges',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />mg/kg
      </a-form-item>

      <a-form-item class="d-inline-block" label="珂立苏" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_2_kls',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />mg/kg
      </a-form-item>
    </div>

    <div v-show="form.getFieldValue('has_pstr')">
      <a-form-item class="d-inline-block" label="第三次" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_3_time',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />小时
      </a-form-item>

      <a-form-item class="d-inline-block" label="固尔苏" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_3_ges',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />mg/kg
      </a-form-item>

      <a-form-item class="d-inline-block" label="珂立苏" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'pstr_3_kls',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />mg/kg
      </a-form-item>
    </div>

    <h5 class="my-3">肺表面活性物质首次使用前临床观察指标</h5>
    <a-form-item label="心率">
      <a-input-number
        v-decorator="[
          'status_preps_hr',
          {
            rules: [{ type: 'integer', message: '请输入整数！' }]
          },
        ]"
        :min="0"
      />次/分
    </a-form-item>

    <a-form-item label="呼吸">
      <a-input-number
        v-decorator="[
          'status_preps_bre',
          {
            rules: [{ type: 'integer', message: '请输入整数！' }]
          },
        ]"
        :min="0"
      />次/分
    </a-form-item>

    <a-form-item label="血压-收缩压">
      <a-input-number
        v-decorator="[
          'status_preps_sp',
          {
            rules: [{ type: 'integer', message: '请输入整数！' }]
          },
        ]"
        :min="0"
      />mmHg
    </a-form-item>

    <a-form-item label="血压-舒张压">
      <a-input-number
        v-decorator="[
          'status_preps_dp',
          {
            rules: [{ type: 'integer', message: '请输入整数！' }]
          },
        ]"
        :min="0"
      />mmHg
    </a-form-item>

    <a-form-item label="SaO2">
      <a-input-number
        v-decorator="[
          'status_preps_sao2',
          {
            rules: [{ type: 'integer', message: '请输入整数！' }]
          },
        ]"
        :min="0"
      />%
    </a-form-item>

    <a-form-item label="肺表面活性物质前有无以下症状" required>
      <a-checkbox-group v-decorator="['symptom_preps', { initialValue: [] }]">
        <a-checkbox v-for="item in options.symptoms" :key="item" :value="item">{{ item }}</a-checkbox>
      </a-checkbox-group>
    </a-form-item>

    <a-form-item label="肺表面活性物质前胸片有无RDS表现" required>
      <a-checkbox-group v-decorator="['rds_preps', { initialValue: [] }]">
        <a-checkbox v-for="item in options.rds" :key="item" :value="item">{{ item }}</a-checkbox>
      </a-checkbox-group>
    </a-form-item>

    <a-form-item label="给药后胸片结果RDS改善情况" required>
      <a-checkbox-group v-decorator="['rds_afterps', { initialValue: [] }]">
        <a-checkbox v-for="item in options.rds" :key="item" :value="item">{{ item }}</a-checkbox>
      </a-checkbox-group>
    </a-form-item>

    <a-form-item label="住院期间是否抗感染治疗" required>
      <a-switch
        v-decorator="[
          'has_anti_infection',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['anti_infection'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <div class="my-3" v-show="form.getFieldValue('has_anti_infection')">
      <a-button
        class="my-1"
        type="dashed"
        @click="visibles['anti_infection'] = true;"
        icon="plus"
      >添加抗生素</a-button>

      <a-list :data-source="form.getFieldValue('anti_infection')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('anti_infection', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号" :span="3">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="名称" :span="2">{{ item.antibiotic }}</a-descriptions-item>
            <a-descriptions-item label="疗程天数">{{ item.days }}天</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormChuyuanAntibiotic
        v-if="visibles['anti_infection']"
        :visible.sync="visibles['anti_infection']"
        @submit="(values) => collection('anti_infection', values)"
      />
    </div>

    <a-form-item label="住院期间是否光疗" required>
      <a-switch
        v-decorator="[
          'has_phototherapy',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['phototherapy_days'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('has_phototherapy')" label="光疗天数">
      <a-input-number
        v-decorator="[
          'phototherapy_days',
          {
            rules: [{ type: 'number', message: '请输入数字！' }]
          },
        ]"
        :min="0"
      />天
    </a-form-item>

    <a-form-item label="住院期间是否输红细胞" required>
      <a-switch
        v-decorator="[
          'has_rbc_transfusion',
          {
            initialValue: false,
            valuePropName: 'checked'
          },
        ]"
        @change="form.resetFields(['rbc_transfusion_nums', 'rbc_transfusion_total'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <div v-show="form.getFieldValue('has_rbc_transfusion')">
      <a-form-item class="d-inline-block" label="输红细胞次数" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'rbc_transfusion_nums',
            {
              rules: [{ type: 'integer', message: '请输入整数！' }]
            },
          ]"
          :min="0"
        />次
      </a-form-item>

      <a-form-item class="d-inline-block" label="总量" style="width: 150px;">
        <a-input-number
          v-decorator="[
            'rbc_transfusion_total',
            {
              rules: [{ type: 'number', message: '请输入数字！' }]
            },
          ]"
          :min="0"
        />ml/kg
      </a-form-item>
    </div>

    <a-form-item :wrapper-col="{ span: 12, offset: 5 }">
      <a-button type="primary" html-type="submit">保存</a-button>
      <a-button class="ms-5" @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </a-form-item>
  </a-form>
</template>

<script>

const options = {
  final: [
    '好转出院',
    '转院',
    '死亡',
    '放弃治疗',
  ],
  diagnosis: [
    '新生儿呼吸窘迫综合症',
    '吸入性肺炎',
    '湿肺',
    '呼吸暂停',
    '感染性肺炎',
    '贫血',
    '红细胞增多症',
    '新生儿血型不合溶血',
    '低血糖症',
    '高血糖症',
    '新生儿高胆红素血症/病理性黄疸',
    '先天性心脏病（动脉导管未闭，房间和缺损，室间隔缺损）',
    '坏死性小肠结肠炎',
    '喂养不耐受',
    '早发型败血症',
    '晚发型败血症',
    '新生儿感染',
    '脑膜炎',
  ],
  infections: [
    '革兰阳性球菌',
    '凝固酶阴性葡萄球菌',
    '革兰阴性杆菌',
    '真菌',
    '病毒',
  ],
  symptoms: [
    '三凹征',
    '青紫',
    '呻吟',
  ],
  rds: [
    'I期',
    'II期',
    'III期',
    'IV期',
  ]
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
      this.form.validateFields((err, values) => {
        if (err) {
          this.$message.error({ content: '校验失败，请重新检查表单！' })
          return
        }

        // 数据处理
        values.case_id = this.$route.params.case_id
        values.date_chuyuan = values.date_chuyuan.format('YYYY-MM-DD')
        values.baby_ga = this.calGa(values.baby_ga_week, values.baby_ga_day)
        values.dena_120 = {
          bool: values.dena_120_reached,
          days: values.dena_120_days,
        }
        values.tracheal_intubation = {
          bool: values.has_trin,
          simv: values.trin_simv,
          hfov: values.trin_hfov,
        }
        values.noninvasive_ventilation = {
          bool: values.has_nove,
          ncpap: values.nove_ncpap,
          bipap: values.nove_bipap,
          nippv: values.nove_nippv,
        }
        values.ps_treatment = {
          bool: values.has_pstr,
          1: { time: values.pstr_1_time, ges: values.pstr_1_ges, kls: values.pstr_1_kls },
          2: { time: values.pstr_2_time, ges: values.pstr_2_ges, kls: values.pstr_2_kls },
          3: { time: values.pstr_3_time, ges: values.pstr_3_ges, kls: values.pstr_3_kls },
        }
        values.status_preps = {
          hr: values.status_preps_hr,
          bre: values.status_preps_bre,
          sp: values.status_preps_sp,
          dp: values.status_preps_dp,
          sao2: values.status_preps_sao2,
        }
        values.phototherapy = {
          bool: values.has_phototherapy,
          days: values.phototherapy_days,
        }
        values.rbc_transfusion = {
          bool: values.has_rbc_transfusion,
          nums: values.rbc_transfusion_nums,
          total: values.rbc_transfusion_total,
        }

        if (this.pk) {
          this.$message.loading({ content: '更新出院表中...', key: 'reqKey' })
          this.$api.case.chuyuan.update(this.pk, values).then(
            (value) => {
              this.$message.success({ content: '更新出院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({ content: '更新出院表失败!', key: 'reqKey' })
            }
          )
        } else {
          this.$message.loading({ content: '添加出院表中...', key: 'reqKey' })
          this.$api.case.chuyuan.create(values).then(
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

    this.$api.case.chuyuan.findOne(this.pk).then(({ data }) => {
      data.date_chuyuan = this.$moment(data.date_chuyuan)
      data.baby_ga_day = this.calGaDay(data.baby_ga)
      data.baby_ga_week = this.calGaWeek(data.baby_ga)

      data.dena_120_reached = data.dena_120.bool
      data.dena_120_days = data.dena_120.days

      data.has_inin = data.intrauterine_infection.length ? true : false
      data.has_noin = data.nosocomial_infection.length ? true : false

      data.has_trin = data.tracheal_intubation.bool
      data.trin_simv = data.tracheal_intubation.simv
      data.trin_hfov = data.tracheal_intubation.hfov

      data.has_nove = data.noninvasive_ventilation.bool
      data.nove_ncpap = data.noninvasive_ventilation.ncpap
      data.nove_bipap = data.noninvasive_ventilation.bipap
      data.nove_nippv = data.noninvasive_ventilation.nippv

      data.has_pstr = data.ps_treatment.bool
      data.pstr_1_time = data.ps_treatment[1].time
      data.pstr_1_ges = data.ps_treatment[1].ges
      data.pstr_1_kls = data.ps_treatment[1].kls
      data.pstr_2_time = data.ps_treatment[2].time
      data.pstr_2_ges = data.ps_treatment[2].ges
      data.pstr_2_kls = data.ps_treatment[2].kls
      data.pstr_3_time = data.ps_treatment[3].time
      data.pstr_3_ges = data.ps_treatment[3].ges
      data.pstr_3_kls = data.ps_treatment[3].kls

      data.status_preps_hr = data.status_preps.hr
      data.status_preps_bre = data.status_preps.bre
      data.status_preps_sp = data.status_preps.sp
      data.status_preps_dp = data.status_preps.dp
      data.status_preps_sao2 = data.status_preps.sao2

      data.has_phototherapy = data.phototherapy.bool
      data.phototherapy_days = data.phototherapy.days

      data.has_anti_infection = data.anti_infection.length ? true : false

      data.has_rbc_transfusion = data.rbc_transfusion.bool
      data.rbc_transfusion_nums = data.rbc_transfusion.nums
      data.rbc_transfusion_total = data.rbc_transfusion.total

      this.form.setFieldsValue(data)
    })
  }
};
</script>
