<template>
  <a-form :form="form" @submit.prevent="onSubmit" autocomplete="off" layout="vertical">
    <a-form-item label="住院日期">
      <a-date-picker
        v-decorator="[
          'date_zhuyuan',
          {
            initialValue: $moment(),
            rules: [{ required: true, message: '请选择住院日期！' }],
          },
        ]"
      />
    </a-form-item>


    <h4 id="enteral-nutrition" class="mb-3 border-bottom">肠内营养</h4>

    <a-form-item label="开始母乳喂养">
      <a-input-number
        v-decorator="[
          'breast_milk_day',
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

    <a-form-item label="开始添加母乳强化剂时奶量">
      <a-input
        v-decorator="[
          'milk_amount',
          {
            rules: [
              { required: false, message: '请输入！' },
              { pattern: /^(NA|\d+)$/, message: '请输入数字或NA！' }
            ],
          },
        ]"
        style="width: 100px"
      />
      ml/kg/d
    </a-form-item>
    <a-form-item label="开始母乳强化为生后">
      第
      <a-input-number
        v-decorator="[
          'breast_enhancer_day',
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

    <a-form-item label="母乳喂养占住院期间肠内营养时间比例（提示：母乳喂养天数/肠内营养天数）">
      <a-input-number
        v-decorator="[
          'breast_milk_proportion',
          {
            rules: [
              { required: true, message: '请输入比例！' },
            { type: 'number', message: '请输入数字！', transform: value => parseFloat(value) },
            ],
          },
        ]"
        step="0.01"
      />
      %
    </a-form-item>


    <a-form-item label="住院期间禁食">
      <a-input-number
        v-decorator="[
          'fasting_num',
          {
            rules: [
              { required: false, message: '请输入次数！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
        :min="0"
        :max="99"
      />
      次
    </a-form-item>

    <a-form-item label="禁食原因">
      <a-select
        v-decorator="['fasting_reason', { initialValue: [] }]"
        mode="tags"
        placeholder="请选择或输入其他禁食原因"
      >
        <a-select-option v-for="item in options.fasting_reason" :key="item" :value="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="恢复出生体重时间">
      <a-input-number
        v-decorator="[
          'regain_weight_day',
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
    <a-form-item class="pb-0 mb-0" label="开始尝试经口喂养时间" required>
      <div style="display: inline-block;">
        <a-input-number
          v-decorator="[
        'start_oral_feeding_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' },
          ],
        },
      ]"
          :min="0"
          :max="99"
        />
        天&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
      </div>
      <div style="display: inline-block;">
        校正胎龄
        <a-input-number
          v-decorator="[
        'corrected_age_week',
        {
          rules: [
            { required: true, message: '请输入周数！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
          :min="0"
          :max="99"
        />
        周
        <!--2024.5.16增加corrected_age_day住院表单中，开始尝试经口喂养时间，校正胎龄只能填个位数，需设置可以填两位的整数，后面增加天（也为整数）。
        完全经口喂养时间，问题相同。-->
        <a-input-number
          v-decorator="[
        'corrected_age_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
          :min="0"
          :max="99"
        />
        天
      </div>
    </a-form-item>
    <a-form-item>
      <!--此item是为了让前端显示更均匀，无其他作用-->
    </a-form-item>
    <a-form-item class="pb-0 mb-0" label="完全经口喂养时间：" required>
      <div style="display: inline-block;">
        生后第
        <a-input-number
          v-decorator="[
        'com_oral_feeding_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' },
          ],
        },
      ]"
          :min="0"
          :max="99"
        />
        天&nbsp; &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;
      </div>
      <div style="display: inline-block;">
        校正
        <a-input-number
          v-decorator="[
        'corrected_week',
        {
          rules: [
            { required: true, message: '请输入周数！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
          :min="0"
          :max="99"
        />
        周
        <a-input-number
          v-decorator="[
        'corrected_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
          :min="0"
          :max="99"
        />
        天
      </div>
    </a-form-item>
    <a-form-item>
      <!--此item是为了让前端显示更均匀，无其他作用-->
    </a-form-item>
    <a-form-item label="肠内营养达120ml/kg/d的日龄">
      <a-input-number
        v-decorator="[
          'e_nutrition_120_day',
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
    <a-form-item label="达足量肠内营养时间">
      <a-input-number
        v-decorator="[
          'full_e_nutrition_day',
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
      天&nbsp;(达到150ml/kg/d并持续3天及以上)
    </a-form-item>

    <a-form-item label="第7天奶量">
      <a-input-number
        v-decorator="[
          'milk_yield_7day',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      ml/kg/d
    </a-form-item>
    <a-form-item label="第14天奶量">
      <a-input-number
        v-decorator="[
          'milk_yield_14day',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      ml/kg/d
    </a-form-item>
    <a-form-item label="第21天奶量">
      <a-input-number
        v-decorator="[
          'milk_yield_21day',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      ml/kg/d
    </a-form-item>
    <a-form-item label="第28天奶量">
      <a-input-number
        v-decorator="[
          'milk_yield_28day',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      ml/kg/d
    </a-form-item>
<!--    <a-form-item label="第28天奶量">-->
<!--      <a-input-number-->
<!--        v-decorator="[-->
<!--          'milk_yield_28day',-->
<!--          {-->
<!--            rules: [-->
<!--              { required: true, message: '请输入！' },-->
<!--              { type: 'integer', message: '请输入整数！' },-->
<!--            ],-->
<!--          },-->
<!--        ]"-->
<!--      />-->
<!--      ml/kg/d-->
<!--    </a-form-item>-->

    <a-form-item class="pb-0 mb-0" label="开始补铁时间：" required>
      <div style="display: inline-block;">
        生后第
        <a-input-number
          v-decorator="[
        'start_iron_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' },
          ],
        },
      ]"
          :min="0"
          :max="99"
        />
        天,
      </div>
      <div style="display: inline-block;">
        补铁
        <a-input-number
          v-decorator="[
        'iron_amount',
        {
          rules: [
            { required: true, message: '请输入！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
        />
        mg/kg/d
      </div>
    </a-form-item>
    <a-form-item>
      <!--此item是为了让前端显示更均匀，无其他作用-->
    </a-form-item>

    <a-form-item class="pb-0 mb-0" label="开始补充维生素D时间：" required>
      <div style="display: inline-block;">
        生后第
        <a-input-number
          v-decorator="[
        'start_vitaminD_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' },
          ],
        },
      ]"
          :min="0"
          :max="99"
        />
        天,
      </div>
      <a-form-item>
        <!--此item是为了让前端显示更均匀，无其他作用-->
      </a-form-item>
      <a-form-item style="display: inline-block;">
        补充维生素D
        <a-input-number
          v-decorator="[
        'vitaminD_amount',
        {
          rules: [
            { required: true, message: '请输入！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
        />
        单位/天
      </a-form-item>
    </a-form-item>
    <a-form-item>
      <!--此item是为了让前端显示更均匀，无其他作用-->
    </a-form-item>
    <a-form-item label="25羟维生素D水平">
      <a-input-number
        v-decorator="[
          'H25_vitaminD_level',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      ng/ml
    </a-form-item>

    <a-form-item label="检查25羟维生素D水平时间为生后第">
      <a-input-number
        v-decorator="[
          'H25_vitaminD_level_checkday',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      天
    </a-form-item>

    <a-form-item class="pb-0 mb-0" label="开始口服补磷时间：" required>
      <div style="display: inline-block;">
        生后第
        <a-input-number
          v-decorator="[
        'start_phosphorus_day',
        {
          rules: [
            { required: true, message: '请输入天数！' },
            { type: 'integer', message: '请输入整数！' },
          ],
        },
      ]"
          :min="0"
          :max="99"
        />
        天,
      </div>
      <a-form-item>
        <!--此item是为了让前端显示更均匀，无其他作用-->
      </a-form-item>
      <a-form-item style="display: inline-block;">
        口服补磷量
        <a-input-number
          v-decorator="[
        'phosphorus_amount',
        {
          rules: [
            { required: true, message: '请输入！' },
            { type: 'integer', message: '请输入整数！' }
          ]
        }
      ]"
        />
        mg/kg/d
      </a-form-item>
    </a-form-item>
    <a-form-item>
      <!--此item是为了让前端显示更均匀，无其他作用-->
    </a-form-item>

    <a-form-item label="住院期间体重增长速度">
      <a-select v-decorator="['weight_gain_rate']" style="width: 150px" allowClear>
        <a-select-option v-for="item in options.weight_gain_rate" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>
    <a-form-item>
      <!--此item是为了让前端显示更均匀，无其他作用-->
    </a-form-item>
    <h4 id="parenteral-nutrition" class="mb-3 border-bottom">肠外营养</h4>
<!-- 2024.5.16入NICU开始肠外营养支持时间的单位为“小时”，数值可以填保留一位小数的数字或NA。
     肠外营养使用时间，可以填整数或NA。-->
    <a-form-item label="入NICU开始肠外营养支持时间：">
      生后
      <a-input
        v-decorator="[
          'start_pare_nutrition',
          {
            rules: [
              { required: true, message: '请输入！' },
              { pattern: /^(NA|\d+(\.\d)?)$/, message: '请输入数字或NA！' },
            ],
          },
        ]"
        style="width: 100px"
      />
      小时
    </a-form-item>

    <a-form-item label="肠外营养使用时间：">
      共
      <a-input
        v-decorator="[
          'pare_nutrition_day',
          {
            rules: [
              { required: true, message: '请输入！' },
              { pattern: /^(NA|\d+)$/, message: '请输入整数或NA！' }
            ],
          },
        ]"
        style="width: 100px"
      />
      天
    </a-form-item>

    <a-form-item label="住院期间是否诊断肠外营养相关胆汁淤积">
      <a-switch
        v-decorator="[
          'has_diagnosis_chole',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <h4 id="nutritional-metabolism" class="mb-3 border-bottom">营养代谢性相关评估</h4>

    <a-form-item label="住院期间碱性磷酸酶（ALP）最高值">
      <a-input-number
        v-decorator="[
          'alp_max_num',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
      />
      U/L
    </a-form-item>

    <a-form-item label="住院期间总胆汁酸（TBA）最高值">
      <a-input-number
        v-decorator="[
          'tba_max_num',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        step="0.1"
      />
      umol/L
    </a-form-item>

    <a-form-item label="住院期间血钙（Ca）最低值">
      <a-input-number
        v-decorator="[
          'ca_min_num',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        step="0.1"
      />
      mmol/L
    </a-form-item>

    <a-form-item label="住院期间血磷（P）最低值">
      <a-input-number
        v-decorator="[
          'p_min_num',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        step="0.01"
      />
      mmol/L
    </a-form-item>


    <h4 id="infect" class="mb-3 border-bottom">感染</h4>

    <a-form-item required>
      <span class="text-wrap" slot="label">是否诊断早发型败血症</span>
      <a-switch
        v-decorator="[
          'has_E_onset_sepsis',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        @change="form.resetFields(['E_onset_sepsis_pathogen'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('has_E_onset_sepsis')" label="早发型败血症病原体">
      <a-select
        v-decorator="[
          'E_onset_sepsis_pathogen',
          {
            initialValue: [],
          },
        ]"
        mode="tags"
        placeholder="请选择或输入病菌"
      >
        <a-select-option v-for="item in options.E_sepsis_method" :key="item" :value="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item required>
      <span class="text-wrap" slot="label">是否晚发型败血症</span>
      <a-switch
        v-decorator="[
          'has_L_onset_sepsis',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        @change="form.resetFields(['L_onset_sepsis_pathogen'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('has_L_onset_sepsis')" label="晚发型败血症病原体">
      <a-select
        v-decorator="[
          'L_onset_sepsis_pathogen',
          {
            initialValue: [],
          },
        ]"
        mode="tags"
        placeholder="请选择或输入病菌"
      >
        <a-select-option v-for="item in options.L_sepsis_method" :key="item" :value="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="抗生素前抽取血培养比例（抗生素前抽取血培养次数/抗生素使用疗程数）">
      <a-input-number
        v-decorator="[
          'blood_culture_ratio',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        step="0.1"
      />
      %
    </a-form-item>

    <a-form-item label="晚发型败血症是否为导管相关感染">
      <a-switch
        v-decorator="[
          'has_catheter_infection',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>
    <a-form-item label="是否诊断呼吸机相关肺炎">
      <a-switch
        v-decorator="[
          'has_VAP',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item label="抗生素使用总时间占住院时间百分比">
      <a-input-number
        v-decorator="[
          'antibiotic_time_proportion',
          {
            rules: [
              { required: true, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        step="0.1"
      />
      %
    </a-form-item>

    <h4 id="system-therapy" class="mb-3 border-bottom">呼吸循环系统治疗</h4>
    <a-form-item label="生后第3天呼吸支持类型">
      <a-select v-decorator="['resp_support_type_3day']" style="width: 200px" allowClear>
        <a-select-option v-for="item in options.resp_support_type1" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>
    <a-form-item label="生后第7天呼吸支持类型">
      <a-select v-decorator="['resp_support_type_7day']" style="width: 200px" allowClear>
        <a-select-option v-for="item in options.resp_support_type1" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>
    <a-form-item label="生后第28天呼吸支持类型">
      <a-select v-decorator="['resp_support_type_28day']" style="width: 200px" allowClear>
        <a-select-option v-for="item in options.resp_support_type2" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>
    <a-form-item label="校正胎龄36周呼吸支持类型">
      <a-select v-decorator="['resp_support_type_36week']" style="width: 200px" allowClear>
        <a-select-option v-for="item in options.resp_support_type2" :key="item">{{ item }}</a-select-option>
      </a-select>
    </a-form-item>


    <a-form-item required>
      <span class="text-wrap" slot="label">住院期间是否输红细胞</span>
      <a-switch
        v-decorator="[
          'rbc_transfusion',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        @change="form.resetFields(['rbc_times','rbc_ml'])"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item v-show="form.getFieldValue('rbc_transfusion')" label="共输红细胞">
      <a-input-number
        v-decorator="[
          'rbc_num',
          {
            rules: [
              { required: false, message: '请输入！' },
              { type: 'integer', message: '请输入数字！' },
            ],
          },
        ]"
        :min=0
      />
      次
    </a-form-item>
    <a-form-item v-show="form.getFieldValue('rbc_transfusion')" label="共输红细胞">
      <a-input-number
        v-decorator="[
          'rbc_capacity',
          {
            rules: [
              { required: false, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min=0
        step="0.1"
      />
      ml/kg
    </a-form-item>

    <a-form-item :wrapper-col="{ span: 12, offset: 5 }">
      <a-button class="me-2 mb-2" type="primary" html-type="submit">保存</a-button>
      <a-button @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </a-form-item>
  </a-form>
</template>

<script>
const options = {
  fasting_reason: [
    '喂养不耐受',
    '坏死性小肠结肠炎或可疑坏死性小肠结肠炎',
    '腹胀或吐奶，但未达喂养不耐受诊断',
  ],

  weight_gain_rate: [
    '<10g/kg/d',
    '10-15g/kg/d',
    '15-20g/kg/d',
    '＞20g/kg/d'
  ],
  E_sepsis_method: [
    '革兰阳性球菌',
    '凝固酶阴性葡萄球菌',
    '革兰阴性杆菌',
    '真菌',
    '病毒'
  ],
  L_sepsis_method: [
    '革兰阳性球菌',
    '凝固酶阴性葡萄球菌',
    '革兰阴性杆菌',
    '真菌',
    '病毒'
  ],

  resp_support_type1: [
    '自主呼吸，无呼吸支持',
    '低流量吸氧',
    '高流量吸氧',
    '无创通气',
    '有创通气'
  ],
  resp_support_type2: [
    '已出院',
    '自主呼吸，无呼吸支持',
    '低流量吸氧',
    '高流量吸氧',
    '无创通气',
    '有创通气'
  ]
}

import {gaMixin} from "assets/js/mixin"

export default {
  mixins: [gaMixin],

  props: {
    pk: [String, Number],
  },

  data() {
    return {
      options,

      visibles: {
        bre: false,
        crp: false,
        bil_pcv: false,
        glu: false,
        be: false,
        bga: false,
      },
    };
  },

  beforeCreate() {
    this.form = this.$form.createForm(this, {name: 'form_zhuyuan'})

    this.form.getFieldDecorator('bre', {initialValue: [], preserve: true});
    this.form.getFieldDecorator('crp', {initialValue: [], preserve: true});
    this.form.getFieldDecorator('bil_pcv', {initialValue: [], preserve: true});
    this.form.getFieldDecorator('glu', {initialValue: [], preserve: true});
    this.form.getFieldDecorator('be', {initialValue: [], preserve: true});
    this.form.getFieldDecorator('be_other', {initialValue: false, preserve: true});
    this.form.getFieldDecorator('bga', {initialValue: [], preserve: true});
  },

  methods: {
    // 切换母乳强化剂
    onBeother() {
      this.form.setFieldsValue({'be_other': !this.form.getFieldValue('be_other')})
      this.form.resetFields(['be_type'])
    },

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
          this.$message.error({content: '表单校验失败，请重新检查所填信息！'})
          return
        }

        // 数据处理
        values.case_id = this.$route.params.case_id
        values.date_created =this.$moment().format('YYYY-MM-DD HH:mm:ss')

        values.date_zhuyuan = values.date_zhuyuan.format('YYYY-MM-DD')
        //values.baby_ga = this.calGa(values.baby_ga_week, values.baby_ga_day)
        // values.date_zhuyuan = 0
        values.baby_ga = 0
        // values.days=0
        // values.baby_weight=0
        // values.baby_height=0
        // values.baby_head_circ=0
        //values.breast_enhancer = {
         // type: values.be_type,
          //other: values.be_other,
         // dosage: values.be_dosage,
     //   }
//values.pvh_ivh = {
         // degree: values.pvh_ivh_degree,
        //  side: values.pvh_ivh_side,
    //    }


        if (this.pk) {
          console.log(123)
          console.log(values)
          this.$message.loading({content: '更新住院表中...', key: 'reqKey'})
          this.$api.case.lowzhuyuan.update(this.pk, values).then(
            (value) => {
              this.$message.success({content: '更新住院表成功!', key: 'reqKey'})
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({content: '更新住院表失败!', key: 'reqKey'})
            }
          )
        } else {
          this.$message.loading({content: '添加住院表中...', key: 'reqKey'})
          console.log(111111)
          console.log(values)
          this.$api.case.lowzhuyuan.create(values).then(
            (value) => {
              this.$message.success({content: '添加住院表成功!', key: 'reqKey'})
              this.$emit("submit", value.data)
            },
            (reason) => {
              console.log(reason)
              this.$message.error({content: '添加住院表失败!', key: 'reqKey'})
            }
          )
        }
      })
    }
  },

  async fetch() {
    if (!this.pk) return

    this.$api.case.lowzhuyuan.findOne(this.pk).then(({data}) => {
      data.date_zhuyuan = this.$moment(data.date_zhuyuan)
      // data.baby_ga_day = this.calGaDay(data.baby_ga)
      // data.baby_ga_week = this.calGaWeek(data.baby_ga)
      // //data.be_type = data.breast_enhancer.type
     // data.be_other = data.breast_enhancer.other
     // data.be_dosage = data.breast_enhancer.dosage
      //data.pvh_ivh_degree = data.pvh_ivh.degree
    //  data.pvh_ivh_side = data.pvh_ivh.side

      this.form.setFieldsValue(data)
    })
  }
};
</script>
