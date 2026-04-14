<template>
  <a-form
    :form="form"
    :label-col="{ md: 24, lg: 6 }"
    :wrapper-col="{ md: 24, lg: 10 }"
    @submit.prevent="onSubmit"
    autocomplete="off"
  >
    <a-form-item label="病例编码">
      <a-input
        v-decorator="[
        'number',
        {
          rules: [
            { required: true, message: '请输入病例编码！' },
          ]
        }]"
        placeholder="请输入病例编码"
      />
    </a-form-item>

    <a-form-item label="所属医院">
      <a-select
        v-decorator="[
          'hospital_id',
          {
            initialValue: $auth.user.hospital_id,
            rules: [
              { required: true, message: '请选择病例所属医院！' },
            ],
          },
        ]"
        disabled
      >
        <a-select-option :value="$auth.user.hospital_id">{{ $auth.user.hospital }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="医生">
      <a-select
        v-decorator="[
          'user_id',
          {
            initialValue: $auth.user.id,
            rules: [
              { required: true, message: '请选择病例所属医生！' },
            ],
          },
        ]"
        disabled
      >
        <a-select-option :value="$auth.user.id">{{ $auth.user.full_name }}</a-select-option>
      </a-select>
    </a-form-item>

    <a-form-item label="病例类型">
      <a-radio-group
        v-decorator="[
        'type',
        {
          rules: [
            { required: true, message: '请选择病例类型！' },
          ]
        }]"
      >
        <a-radio v-for="item in options.type" :key="item" :value="item">{{ item }}</a-radio>
      </a-radio-group>
    </a-form-item>

    <a-form-item :wrapper-col="{ lg: { span: 12, offset: 6 } }">
      <a-button type="primary" html-type="submit">保存</a-button>
    </a-form-item>
  </a-form>
</template>

<script>
const options = {
  type: [

    "晚期早产",
    "极低早产",
  ]
}
////2024.5.15 根据要求去除 "极低体重",
export default {
  data() {
    return {
      options,
    };
  },

  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_case' })
  },

  methods: {
    onSubmit(e) {
      this.form.validateFields((err, values) => {
        if (err) {
          this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
          return
        }

        this.$message.loading({ content: '创建病例中...', key: 'reqKey' })
        this.$api.case.create(values).then((value) => {
          this.$message.success({ content: '创建病例成功!', key: 'reqKey' })
          this.$emit('submit', value.data)
        })
      })
    }
  }
};
</script>
