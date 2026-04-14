<template>
  <a-modal
    :visible="visible"
    title="添加血气分析检测"
    okText="添加"
    @cancel="() => $emit('update:visible', false)"
    @ok="onOk"
  >
    <a-form :form="form" :label-col="{ span: 4 }">
      <a-form-item label="PH">
        <a-input-number
          v-decorator="[
            'ph',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />
      </a-form-item>

      <a-form-item label="PO2">
        <a-input-number
          v-decorator="[
            'po2',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />mmHg
      </a-form-item>

      <a-form-item label="PaCO2">
        <a-input-number
          v-decorator="[
            'paco2',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />mmHg
      </a-form-item>

      <a-form-item label="BE">
        <a-input-number
          v-decorator="[
            'be',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />
      </a-form-item>

      <a-form-item label="HCO3-">
        <a-input-number
          v-decorator="[
            'hco3',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />
      </a-form-item>

      <a-form-item label="SaO2">
        <a-input-number
          v-decorator="[
            'sao2',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />
      </a-form-item>

      <a-form-item label="采样时间">
        <a-date-picker
          v-decorator="[
            'time',
            {
              initialValue: $moment(),
              rules: [{ required: true, message: '请选择采样时间！' }],
            }
          ]"
          :show-time="{ format: 'HH:mm' }"
          format="YYYY-MM-DD HH:mm"
        />
      </a-form-item>
    </a-form>
  </a-modal>
</template>

<script>
export default {
  props: ['visible'],

  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_zhuyuan_be' });
  },

  methods: {
    onOk() {
      this.form.validateFields((err, values) => {
        if (err) return

        // 数据处理
        values.time = values.time.format('YYYY-MM-DD HH:mm')

        this.$emit('submit', values)
        this.$emit('update:visible', false)
        this.form.resetFields()
      })
    }
  }
}
</script>