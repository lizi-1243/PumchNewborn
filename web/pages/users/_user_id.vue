<template>
  <div class="m-3 bg-white">
    <a-page-header :title="this.title+'信息详情'" @back="$router.push('/users')" />
      <a-form
    :form="form"
    :label-col="{ md: 24, lg: 6 }"
    :wrapper-col="{ md: 24, lg: 10 }"
    @submit.prevent="onSubmit"
    autocomplete="off"
  >
    <a-form-item label="用户名">
      <a-input
        v-decorator="[
        'username',
        {
        }]"
        placeholder="请输入您的用户名"
      />
    </a-form-item>

        <a-form-item label="姓氏">
      <a-input
        v-decorator="[
        'last_name',
        {
        }]"
        placeholder="请输入您的姓氏"
      />
    </a-form-item>

        <a-form-item label="名字">

      <a-input
        v-decorator="[
        'first_name',
        {
        }]"
        placeholder="请输入您的名字"
      />
    </a-form-item>

        <a-form-item label="密码">
      <a-input
      :disabled=true
      type="password"
        v-decorator="[
        'password',
        {
        }]"
        placeholder="请输入密码"
      />
    </a-form-item>

        <a-form-item label="所属医院">
      <a-input
        :disabled=true
        v-decorator="[
        'hospital_id',
        {
        }]"
        placeholder="请输入所属医院"
      />
    </a-form-item>

        <a-form-item label="电子邮箱">
      <a-input
        v-decorator="[
        'email',
        {
        }]"
        placeholder="请输入电子邮箱"
      />
    </a-form-item>

            <a-form-item label="性别">
      <a-input
        v-decorator="[
        'gender',
        {
        }]"
        placeholder="请输入您的性别"
      />
    </a-form-item>

            <a-form-item label="电话">
      <a-input
        v-decorator="[
        'phone',
        {
        }]"
        placeholder="请输入您的联系电话"
      />
    </a-form-item>

    <a-form-item label="管理人员" v-if="false">
      <a-radio-group
        v-decorator="[
        'is_superuser',
        {
          rules: [
            { required: true, message: '是否为管理人员' },
          ]
        }]"
      >
        <a-radio v-for="item in options.type" :key="item" :value="item">{{ item }}</a-radio>
      </a-radio-group>
    </a-form-item>

    <a-form-item label="是否活跃" v-if="false">
      <a-radio-group
        v-decorator="[
        'is_active',
        {
          rules: [
            { required: true, message: '请选择用户是否活跃' },
          ]
        }]"
      >
        <a-radio v-for="item in options.type" :key="item" :value="item">{{ item }}</a-radio>
      </a-radio-group>
    </a-form-item>

    <a-form-item label="是否是超级用户" v-if="false">
      <a-radio-group
        v-decorator="[
        'is_superuser',
        {
          rules: [
            { required: true, message: '请选择是否为超级用户' },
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
  </div>
</template>

<script>
const options = {
  type: [
    true,
    false
  ]
}

export default {
  head() {
    return {
      title: '新建病例',
    }
  },
  data() {
    return {
      user:"",
      options,
    };
  },


  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_case' })
  },


  methods: {
    // 更新信息
    Back(data) {
      this.$router.push({
        name: 'users',
        
      })
    },

    onSubmit(data) {
      this.$router.push({
        name: 'users-user_id',
        params: { user_id: record.id, user: record}
      })
    },
        onSubmit(e) {
      this.form.validateFields((err, values) => {
        if (err) {
          this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
          return
        }
        console.log(values)
        this.$message.loading({ content: '更新信息中...', key: 'reqKey' })
        

        //此处应该改后台api，更新用户信息
        values.hospital_id = this.user.hospital_id
        values.role = this.user.role
        this.$message.loading({ content: '更新用户信息中...', key: 'reqKey' })
          this.$api.case.updateUser(this.user.id, values).then(
            (value) => {
              this.$message.success({ content: '更新用户信息成功!', key: 'reqKey' })
              this.$emit("submit", value.data)
              this.$router.push({name: 'users', })
            },
            (reason) => {
              this.$message.error({ content: '更新用户信息失败!', key: 'reqKey' })
            }
          )
      })
    }
    
  },
  async fetch() {
    if(this.$auth.user.role=='3'){
      this.$auth.logout()
      this.$notification.error({
        message: '错误',
        description: '请检查您的登录权限！',
      })      
    }     
    if(localStorage.getItem("Role")==1){
      this.title = "负责人"
    }
    else if(localStorage.getItem("Role")==2){
      this.title = "采集员"
    }
    this.user=this.$route.params.user

    this.form.getFieldDecorator('username', { initialValue: this.user.username })
    this.form.getFieldDecorator('last_name', { initialValue: this.user.last_name })
    this.form.getFieldDecorator('first_name', { initialValue: this.user.first_name })
    this.form.getFieldDecorator('password', { initialValue: this.user.password })
    this.form.getFieldDecorator('hospital_id', { initialValue: this.user.hospital })
    this.form.getFieldDecorator('email', { initialValue: this.user.email })
    this.form.getFieldDecorator('gender', { initialValue: this.user.gender })
    this.form.getFieldDecorator('phone', { initialValue: this.user.phone })

    }
}
</script>