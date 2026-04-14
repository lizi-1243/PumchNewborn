<template>
  <a-modal
    :visible="visible"
    title="添加生化检测"
    okText="添加"
    @cancel="() => $emit('update:visible', false)"
    @ok="onOk"
  >
    <a-form :form="form" :label-col="{ span: 4 }">
      <a-form-item label="ALT">
        <a-input-number
          v-decorator="[
            'alt',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />U/L
      </a-form-item>

      <a-form-item label="GGT">
        <a-input-number
          v-decorator="[
            'ggt',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />U/L
      </a-form-item>

      <a-form-item label="TBA">
        <a-input-number
          v-decorator="[
            'tba',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />umol/L
      </a-form-item>

      <a-form-item label="ALP">
        <a-input-number
          v-decorator="[
            'alp',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />U/L
      </a-form-item>

      <a-form-item label="Ca">
        <a-input-number
          v-decorator="[
            'ca',
            {
              initialValue: 0,
             rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />umol/L
      </a-form-item>

      <a-form-item label="P">
        <a-input-number
          v-decorator="[
            'p',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />umol/L
      </a-form-item>

      <a-form-item label="PA">
        <a-input-number
          v-decorator="[
            'pa',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />mg/L
      </a-form-item>

      <a-form-item label="BUN">
        <a-input-number
          v-decorator="[
            'bun',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />umol/L
      </a-form-item>

      <a-form-item label="TBIL">
        <a-input-number
          v-decorator="[
            'tbil',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />umol/L
      </a-form-item>

      <a-form-item label="DBIL">
        <a-input-number
          v-decorator="[
            'dbil',
            {
              initialValue: 0,
              rules: [{ type: 'number', message: '请填写数字！' }],
            }
          ]"
        />umol/L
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