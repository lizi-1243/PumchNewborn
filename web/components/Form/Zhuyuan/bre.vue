<template>
  <a-modal
    :visible="visible"
    title="添加血常规检测"
    okText="添加"
    @cancel="() => $emit('update:visible', false)"
    @ok="onOk"
  >
    <a-form :form="form" :label-col="{ span: 4 }">
      <a-form-item label="WBC">
        <a-input-number
          v-decorator="[
            'wbc',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            },
          ]"
        />1e9/L
      </a-form-item>

      <a-form-item label="HGB">
        <a-input-number
          v-decorator="[
            'hgb',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            },
          ]"
        />g/L
      </a-form-item>

      <a-form-item label="PLT">
        <a-input-number
          v-decorator="[
            'plt',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            },
          ]"
        />g/L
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
    this.form = this.$form.createForm(this, { name: 'form_zhuyuan_bre' });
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