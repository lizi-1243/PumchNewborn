<template>
  <div class="m-3 bg-white">
    <a-page-header title="医院信息详情" @back="$router.push('/hospitals')" />

      <a-form
    :form="form"
    :label-col="{ md: 24, lg: 6 }"
    :wrapper-col="{ md: 24, lg: 10 }"
    @submit.prevent="onSubmit"
    autocomplete="off"
  >
    <a-form-item label="医院名称">
      <a-input
      :disabled=true
        v-decorator="[
        'name',
        {
        }]"
        placeholder="请输入医院全称"
      />
    </a-form-item>

        <a-form-item label="医院地址">
      <a-input
        v-decorator="[
        'address',
        {
        }]"
        placeholder="请输入医院地址"
      />
    </a-form-item>

        <a-form-item label="医院负责人">
      <a-input
        v-decorator="[
        'manager',
        {
        }]"
        placeholder="请输入医院负责人"
      />
    </a-form-item>

        <a-form-item label="医院电话">
      <a-input
        v-decorator="[
        'phone',
        {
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
  data(){
    return {
      hospital:"",
    }
  },

  head() {
    return {
      title: '新建病例',
    }
  },


  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_case' })
  },


  methods: {
    Back(data) {
      this.$router.push({
        name: 'hospitals',
      })
    },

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
        if (err) {
          this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
          return
        }
        this.$message.loading({ content: '更新医院信息中...', key: 'reqKey' })
        

        //此处应该改后台api，更新用户信息
        this.$message.loading({ content: '更新医院信息中...', key: 'reqKey' })
          this.$api.case.updateHospital(this.hospital.id, values).then(
            (value) => {
              this.$message.success({ content: '更新医院用户信息成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
              this.$router.push({name: 'hospitals', })
            },
            (reason) => {
              this.$message.error({ content: '更新医院信息失败!', key: 'reqKey' })
            }
          )
      })
    }
    
  },
    async fetch() {
      if(this.$auth.user.role!='1'){
      this.$auth.logout()
      this.$notification.error({
        message: '错误',
        description: '请检查您的登录权限！',
      })      
    }        
      this.hospital=this.$route.params.hospital

      console.log("信息为",this.hospital)


      this.form.getFieldDecorator('name', { initialValue: this.hospital.name })
      this.form.getFieldDecorator('address', { initialValue: this.hospital.address })
      this.form.getFieldDecorator('manager', { initialValue: this.hospital.manager })
      this.form.getFieldDecorator('phone', { initialValue: this.hospital.phone })
      
  }
}
</script>