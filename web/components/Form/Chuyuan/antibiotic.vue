<template>
  <a-modal
    :visible="visible"
    title="添加生化检测"
    okText="添加"
    @cancel="() => $emit('update:visible', false)"
    @ok="onOk"
  >
    <a-form :form="form" :label-col="{ span: 6 }" :wrapper-col="{ span: 12 }">
      <a-form-item v-if="!other" label="抗生素类型">
        <a-select
          v-decorator="[
            'antibiotic',
            { rules: [{ required: true, message: '请选择抗生素类型！' }] },
          ]"
          placeholder="请选择抗生素类型"
          allowClear
        >
          <a-select-option v-for="item in options.antibiotics" :key="item">{{ item }}</a-select-option>
        </a-select>
        <a-checkbox :checked="other" @change="onOhter">其他</a-checkbox>
      </a-form-item>

      <a-form-item v-else label="抗生素类型">
        <a-input
          v-decorator="[
            'antibiotic',
            { rules: [{ required: true, message: '请输入其他抗生素类型！' }] },
          ]"
          placeholder="请输入其他抗生素"
          allowClear
        ></a-input>
        <a-checkbox :checked="other" @change="onOhter">其他</a-checkbox>
      </a-form-item>

      <a-form-item label="疗程天数">
        <a-input-number
          v-decorator="[
            'days',
            {
              initialValue: 0,
              rules: [
                { required: true, message: '请输入疗程天数！' },
                { type: 'number', message: '请输入数字！' },
              ]
            }
          ]"
          :min="0"
        />天
      </a-form-item>
    </a-form>
  </a-modal>
</template>

<script>
const options = {
  antibiotics: [
    '青霉素',
    '阿莫西林/克拉维酸钾',
    '哌拉西林/他唑巴坦',
    '头孢他啶',
    '头孢吡肟',
    '头孢曲松',
    '头孢哌酮/舒巴坦',
    '美洛培南',
    '万古霉素',
    '利奈唑胺',
    '氟康唑',
    '阿奇霉素',
  ]
}

export default {
  props: ['visible'],

  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_chuyuan_antibiotic' });
  },

  data() {
    return {
      options,
      other: false
    }
  },

  methods: {
    onOhter() {
      this.other = !this.other
      this.form.resetFields(['antibiotic'])
    },
    onOk() {
      this.form.validateFields((err, values) => {
        if (err) return

        this.$emit('submit', values)
        this.$emit('update:visible', false)
        this.form.resetFields()
      })
    }
  }
}
</script>