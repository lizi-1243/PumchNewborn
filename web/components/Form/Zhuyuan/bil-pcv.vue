<template>
  <a-modal
    :visible="visible"
    title="添加BIL、PCV检测"
    okText="添加"
    @cancel="() => $emit('update:visible', false)"
    @ok="onOk"
  >
    <a-form :form="form" :label-col="{ span: 10 }">
      <a-form-item label="末梢血胆红素(BIL)">
        <a-input-number
          v-decorator="[
            'bil',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />mg/dl
      </a-form-item>

      <a-form-item label="末梢血红细胞压积(PCV)">
        <a-input-number
          v-decorator="[
            'pcv',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />%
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
    this.form = this.$form.createForm(this, { name: 'form_zhuyuan_bil_pcv' });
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