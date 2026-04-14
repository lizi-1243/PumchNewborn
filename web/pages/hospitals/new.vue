<template>
  <div class="m-3 bg-white">
    <a-page-header title="新建医院" @back="$router.push('/hospitals')" />

      <a-form
    :form="form"
    :label-col="{ md: 24, lg: 6 }"
    :wrapper-col="{ md: 24, lg: 10 }"
    @submit.prevent="onSubmit"
    autocomplete="off"
  >
    <a-form-item label="医院名称">
      <a-input
        v-decorator="[
        'name',
        {
          rules: [
            { required: true, message: '请输入医院名称！' },
          ]
        }]"
        placeholder="请输入医院全称"
      />
    </a-form-item>

        <a-form-item label="医院地址">
      <a-input
        v-decorator="[
        'address',
        {
          rules: [
            { required: true, message: '请输入医院地址！' },
          ]
        }]"
        placeholder="请输入医院地址"
      />
    </a-form-item>

        <a-form-item label="医院负责人">
      <a-input
        v-decorator="[
        'manager',
        {
          rules: [
            { required: true, message: '请输入医院负责人！' },
          ]
        }]"
        placeholder="请输入医院负责人"
      />
    </a-form-item>

        <a-form-item label="医院电话">
      <a-input
        v-decorator="[
        'phone',
        {
          rules: [
            { required: true, message: '请输入医院电话！' },
          ]
        }]"
        placeholder="请输入医院电话"
      />
    </a-form-item>

    


    <a-form-item :wrapper-col="{ lg: { span: 12, offset: 6 } }">
      <a-button type="primary" html-type="submit">保存</a-button>
    </a-form-item>
  </a-form>
  </div>
</template>

<script>
const options = {
  type: [
    "极低体重",
    "晚期早产",
  ]
}

export default {
  head() {
    return {
      title: '新建病例',
    }
  },


  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_case' })
  },


  methods: {
    // 创建病例
    onSubmit(data) {
      this.$router.push({
        name: 'cases-case_id',
        params: {
          case_id: data.id
        }
      })
    },
        onSubmit(e) {
      this.form.validateFields((err, values) => {
        // if (err) {
        //   this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
        //   return
        // }
                console.log(values)
        this.$message.loading({ content: '创建医院中...', key: 'reqKey' })
        this.$api.case.createHospital(values).then((value) => {
          this.$message.success({ content: '创建医院成功!', key: 'reqKey' })
          this.$emit('submit', value.data)
          this.$router.replace("/hospitals")
        })
      })
    }
    
  },
    async fetch() {
      console.log("新增医院/编辑医院")
      if(this.$auth.user.role!='1'){
      this.$auth.logout()
      this.$notification.error({
        message: '错误',
        description: '请检查您的登录权限！',
      })      
    }      
  }
}
</script>