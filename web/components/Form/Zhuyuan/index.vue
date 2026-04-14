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

    <a-form-item>
      <template slot="label">
        <a-tooltip title="未测量时请填写0">
          今日体重
          <a-icon type="info-circle" theme="filled" />
        </a-tooltip>
      </template>

      <a-input-number
        v-decorator="[
          'baby_weight',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入新生儿体重！' },
              { type: 'integer', message: '请输入整数！' },
            ],
          },
        ]"
        :min="0"
      />g
    </a-form-item>

    <a-form-item>
      <template slot="label">
        <a-tooltip title="未测量时请填写0">
          今日身长
          <a-icon type="info-circle" theme="filled" />
        </a-tooltip>
      </template>

      <a-input-number
        v-decorator="[
          'baby_height',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入新生儿身长！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />cm
    </a-form-item>

    <a-form-item>
      <template slot="label">
        <a-tooltip title="未测量时请填写0">
          今日头围
          <a-icon type="info-circle" theme="filled" />
        </a-tooltip>
      </template>

      <a-input-number
        v-decorator="[
          'baby_head_circ',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入新生儿头围！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />cm
    </a-form-item>

    <h4 id="enteral-nutrition" class="mb-3 border-bottom">肠内营养</h4>

    <a-form-item label="母乳(67kcal/100ml)">
      <a-input-number
        v-decorator="[
          'breast_milk',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />ml
    </a-form-item>

    <a-form-item v-if="!form.getFieldValue('be_other')" label="母乳强化剂">
      <a-select
        v-decorator="[
          'be_type',
          {
            initialValue: options.breast_enhancer[0],
            rules: [{ required: true, message: '请选择母乳强化剂类型！' }],
          },
        ]"
        placeholder="请选择母乳强化剂类型"
        style="width: 280px"
        allowClear
      >
        <a-select-option v-for="item in options.breast_enhancer" :key="item">
          {{
            item
          }}
        </a-select-option>
      </a-select>

      <a-checkbox class="ms-2" :checked="form.getFieldValue('be_other')" @change="onBeother">其他</a-checkbox>
    </a-form-item>

    <a-form-item v-else label="母乳强化剂">
      <a-input
        v-decorator="[
          'be_type',
          {
            rules: [{ required: true, message: '请输入其他母乳强化剂类型！' }],
          },
        ]"
        placeholder="请输入其他母乳强化剂类型"
        style="width: 280px"
        allowClear
      ></a-input>

      <a-checkbox class="ms-2" :checked="form.getFieldValue('be_other')" @change="onBeother">其他</a-checkbox>
    </a-form-item>

    <a-form-item label="母乳强化剂用量">
      <a-input-number
        v-decorator="[
          'be_dosage',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入母乳强化剂用量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />
    </a-form-item>

    <a-form-item label="早产儿配方奶(81kcal/100ml)">
      <a-input-number
        v-decorator="[
          'premature_formulas',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入早产儿配方奶用量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />ml
    </a-form-item>

    <a-form-item label="早产儿出院后配方奶(74kcal/100ml)">
      <a-input-number
        v-decorator="[
          'postdischarge_formulas',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入早产儿出院后配方奶用量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />ml
    </a-form-item>

    <a-form-item label="足月儿配方奶(67kcal/100ml)">
      <a-input-number
        v-decorator="[
          'normal_formulas',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入足月儿配方奶用量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />ml
    </a-form-item>

    <h4 id="parenteral-nutrition" class="mb-3 border-bottom">肠外营养</h4>

    <a-form-item label="氨基酸">
      <a-input-number
        v-decorator="[
          'amino_acid',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入氨基酸浓度！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />g/kg/d
    </a-form-item>

    <a-form-item label="脂肪乳">
      <a-input-number
        v-decorator="[
          'fat_emulsion',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入脂肪乳浓度！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />g/kg/d
    </a-form-item>

    <a-form-item label="葡萄糖">
      <a-input-number
        v-decorator="[
          'glucose',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入葡萄糖浓度！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />g/kg/d
    </a-form-item>

    <h5 class="mb-3">口服或静脉补充剂</h5>
    <a-form-item label="钙">
      <a-input-number
        v-decorator="[
          'calcium',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入钙含量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />mg/d
    </a-form-item>

    <a-form-item label="磷">
      <a-input-number
        v-decorator="[
          'phosphorus',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入磷含量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />mg/d
    </a-form-item>
    <a-form-item label="维生素D">
      <a-input-number
        v-decorator="[
          'vitamin_d',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入维生素D含量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />IU/d
    </a-form-item>

    <a-form-item label="铁剂">
      <a-input-number
        v-decorator="[
          'iron',
          {
            initialValue: 0,
            rules: [
              { required: true, message: '请输入铁剂含量！' },
              { type: 'number', message: '请输入数字！' },
            ],
          },
        ]"
        :min="0"
      />mg/kg/d
    </a-form-item>

    <h4 id="laboratory-test" class="mb-3 border-bottom">化验</h4>

    <div>
      <h5 class="my-3">血常规</h5>

      <a-button class="my-1" type="dashed" @click="visibles['bre'] = true" icon="plus">添加血常规检测</a-button>

      <a-list :data-source="form.getFieldValue('bre')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('bre', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="采样时间" :span="2">{{ item.time }}</a-descriptions-item>
            <a-descriptions-item label="WBC" :span="2">{{ item.wbc }}*1e9/L</a-descriptions-item>
            <a-descriptions-item label="HGB">{{ item.hgb }}g/L</a-descriptions-item>
            <a-descriptions-item label="PLT">{{ item.plt }}*1e9/L</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormZhuyuanBre
        v-if="visibles['bre']"
        :visible.sync="visibles['bre']"
        @submit="(values) => collection('bre', values)"
      />
    </div>

    <div>
      <h5 class="my-3">CRP</h5>

      <a-button class="my-1" type="dashed" @click="visibles['crp'] = true" icon="plus">添加CRP检测</a-button>

      <a-list :data-source="form.getFieldValue('crp')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('crp', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="采样时间" :span="2">{{ item.time }}</a-descriptions-item>
            <a-descriptions-item label="CRP">{{ item.crp }}mg/L</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormZhuyuanCrp
        v-if="visibles['crp']"
        :visible.sync="visibles['crp']"
        @submit="(values) => collection('crp', values)"
      />
    </div>

    <div>
      <h5 class="my-3">末梢血胆红素(BIL)、末梢血红细胞压积(PCV)</h5>

      <a-button
        class="my-1"
        type="dashed"
        @click="visibles['bil_pcv'] = true"
        icon="plus"
      >添加BIL PCV检测</a-button>

      <a-list :data-source="form.getFieldValue('bil_pcv')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('bil_pcv', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="采样时间" :span="2">{{ item.time }}</a-descriptions-item>
            <a-descriptions-item label="BIL">{{ item.bil }}mg/dl</a-descriptions-item>
            <a-descriptions-item label="PCV">{{ item.pcv }}%</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormZhuyuanBilPcv
        v-if="visibles['bil_pcv']"
        :visible.sync="visibles['bil_pcv']"
        @submit="(values) => collection('bil_pcv', values)"
      />
    </div>

    <div>
      <h5 class="my-3">血糖(GLU)</h5>

      <a-button class="my-1" type="dashed" @click="visibles['glu'] = true" icon="plus">添加血糖检测</a-button>

      <a-list :data-source="form.getFieldValue('glu')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('glu', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="采样时间" :span="2">{{ item.time }}</a-descriptions-item>
            <a-descriptions-item label="GLU">{{ item.glu }}mg/dl</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormZhuyuanGlu
        v-if="visibles['glu']"
        :visible.sync="visibles['glu']"
        @submit="(values) => collection('glu', values)"
      />
    </div>

    <div>
      <h5 class="my-3">生化</h5>

      <a-button class="my-1" type="dashed" @click="visibles['be'] = true" icon="plus">添加生化检测</a-button>

      <a-list :data-source="form.getFieldValue('be')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('be', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="采样时间" :span="2">{{ item.time }}</a-descriptions-item>
            <a-descriptions-item label="ALT">{{ item.alt }}U/L</a-descriptions-item>
            <a-descriptions-item label="GGT">{{ item.ggt }}U/L</a-descriptions-item>
            <a-descriptions-item label="TBA">{{ item.tba }}umol/L</a-descriptions-item>
            <a-descriptions-item label="ALP">{{ item.alp }}U/L</a-descriptions-item>
            <a-descriptions-item label="Ca">{{ item.ca }}umol/L</a-descriptions-item>
            <a-descriptions-item label="P">{{ item.p }}umol/L</a-descriptions-item>
            <a-descriptions-item label="PA">{{ item.pa }}mg/L</a-descriptions-item>
            <a-descriptions-item label="BUN">{{ item.bun }}umol/L</a-descriptions-item>
            <a-descriptions-item label="TBIL">{{ item.tbil }}umol/L</a-descriptions-item>
            <a-descriptions-item label="DBIL">{{ item.dbil }}umol/L</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormZhuyuanBe
        v-if="visibles['be']"
        :visible.sync="visibles['be']"
        @submit="(values) => collection('be', values)"
      />
    </div>

    <div>
      <h5 class="my-3">血气分析</h5>

      <a-button class="my-1" type="dashed" @click="visibles['bga'] = true" icon="plus">添加血气分析检测</a-button>

      <a-list :data-source="form.getFieldValue('bga')" bordered>
        <a-list-item slot="renderItem" slot-scope="item, index">
          <a-button slot="actions" @click="remove('bga', item)">删除</a-button>

          <a-descriptions>
            <a-descriptions-item label="序号">{{ index + 1 }}</a-descriptions-item>
            <a-descriptions-item label="采样时间" :span="2">{{ item.time }}</a-descriptions-item>
            <a-descriptions-item label="PH">{{ item.ph }}</a-descriptions-item>
            <a-descriptions-item label="PO2" :span="2">{{ item.po2 }}mmHg</a-descriptions-item>
            <a-descriptions-item label="PaCO2" :span="2">{{ item.paco2 }}mmHg</a-descriptions-item>
            <a-descriptions-item label="BE">{{ item.be }}</a-descriptions-item>
            <a-descriptions-item label="HCO3-">{{ item.hco3 }}</a-descriptions-item>
            <a-descriptions-item label="SaO2">{{ item.sao2 }}</a-descriptions-item>
          </a-descriptions>
        </a-list-item>
      </a-list>

      <LazyFormZhuyuanBga
        v-if="visibles['bga']"
        :visible.sync="visibles['bga']"
        @submit="(values) => collection('bga', values)"
      />
    </div>

    <h4 id="examinations" class="my-3 border-bottom">检查</h4>

    <h5 class="mb-3">头颅超声</h5>

    <a-form-item class="pb-0 mb-0 ant-form-inline" label="脑室周围-脑室内出血">
      <a-form-item>
        <a-select v-decorator="['pvh_ivh_degree']" placeholder="程度" style="width: 150px" allowClear>
          <a-select-option v-for="item in options.pvh_ivh_degree" :key="item">{{ item }}</a-select-option>
        </a-select>
      </a-form-item>

      <a-form-item>
        <a-select v-decorator="['pvh_ivh_side']" placeholder="单/双侧" style="width: 150px" allowClear>
          <a-select-option v-for="item in options.pvh_ivh_side" :key="item">{{ item }}</a-select-option>
        </a-select>
      </a-form-item>
    </a-form-item>

    <a-form-item label="脑室周围是否白质软化">
      <a-switch
        v-decorator="[
          'has_pvl',
          {
            initialValue: false,
            valuePropName: 'checked',
          },
        ]"
        checked-children="是"
        un-checked-children="否"
      />
    </a-form-item>

    <a-form-item :wrapper-col="{ span: 12, offset: 5 }">
      <a-button class="me-2 mb-2" type="primary" html-type="submit">保存</a-button>
      <a-button @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </a-form-item>
  </a-form>
</template>

<script>
const options = {
  breast_enhancer: [
    '无',
    '雀巢',
    '雅培',
    '美赞臣',
  ],
  pvh_ivh_degree: [
    '无',
    'I度',
    'II度',
    'III度',
    'IV度',
  ],
  pvh_ivh_side: [
    '无',
    '左侧',
    '右侧',
    '双侧',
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
    this.form = this.$form.createForm(this, { name: 'form_zhuyuan' })

    this.form.getFieldDecorator('bre', { initialValue: [], preserve: true });
    this.form.getFieldDecorator('crp', { initialValue: [], preserve: true });
    this.form.getFieldDecorator('bil_pcv', { initialValue: [], preserve: true });
    this.form.getFieldDecorator('glu', { initialValue: [], preserve: true });
    this.form.getFieldDecorator('be', { initialValue: [], preserve: true });
    this.form.getFieldDecorator('be_other', { initialValue: false, preserve: true });
    this.form.getFieldDecorator('bga', { initialValue: [], preserve: true });
  },

  methods: {
    // 切换母乳强化剂
    onBeother() {
      this.form.setFieldsValue({ 'be_other': !this.form.getFieldValue('be_other') })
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
          this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
          return
        }

        // 数据处理
        values.case_id = this.$route.params.case_id
        values.date_zhuyuan = values.date_zhuyuan.format('YYYY-MM-DD')
        values.baby_ga = this.calGa(values.baby_ga_week, values.baby_ga_day)
        values.breast_enhancer = {
          type: values.be_type,
          other: values.be_other,
          dosage: values.be_dosage,
        }
        values.pvh_ivh = {
          degree: values.pvh_ivh_degree,
          side: values.pvh_ivh_side,
        }

        if (this.pk) {
          this.$message.loading({ content: '更新住院表中...', key: 'reqKey' })
          this.$api.case.zhuyuan.update(this.pk, values).then(
            (value) => {
              this.$message.success({ content: '更新住院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({ content: '更新住院表失败!', key: 'reqKey' })
            }
          )
        } else {
          this.$message.loading({ content: '添加住院表中...', key: 'reqKey' })
          this.$api.case.zhuyuan.create(values).then(
            (value) => {
              this.$message.success({ content: '添加住院表成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
            },
            (reason) => {
              this.$message.error({ content: '添加住院表失败!', key: 'reqKey' })
            }
          )
        }
      })
    }
  },

  async fetch() {
    if (!this.pk) return

    this.$api.case.zhuyuan.findOne(this.pk).then(({ data }) => {
      data.date_zhuyuan = this.$moment(data.date_zhuyuan)
      data.baby_ga_day = this.calGaDay(data.baby_ga)
      data.baby_ga_week = this.calGaWeek(data.baby_ga)
      data.be_type = data.breast_enhancer.type
      data.be_other = data.breast_enhancer.other
      data.be_dosage = data.breast_enhancer.dosage
      data.pvh_ivh_degree = data.pvh_ivh.degree
      data.pvh_ivh_side = data.pvh_ivh.side

      this.form.setFieldsValue(data)
    })
  }
};
</script>
