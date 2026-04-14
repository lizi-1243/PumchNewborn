<template>
  <a-layout style="min-height: 100vh">
    <a-layout-content>
      <div class="mt-5 mx-auto p-5 bg-white" style="width: 400px;">
        <h4>系统登录</h4>
        <a-divider />
        <a-form :form="form" @submit="onSubmit">
          <a-form-item>
            <a-input
              v-decorator="[
                'username', { rules: [{ required: true, message: '请输入用户名!' }], },
              ]"
              placeholder="用户名"
              allowClear
            >
              <a-icon slot="prefix" type="user" />
            </a-input>
          </a-form-item>
          <a-form-item>
            <a-input
              v-decorator="[
                'password', { rules: [{ required: true, message: '请输入密码!' }], },
              ]"
              type="password"
              placeholder="密码"
              allowClear
            >
              <a-icon slot="prefix" type="lock" />
            </a-input>
          </a-form-item>

          <a-form-item>
            <a-button class="w-100" type="primary" html-type="submit" :loading="loading">登录</a-button>
          </a-form-item>
        </a-form>
        <a-alert v-if="isLoginError" type="error" message="无效的用户名或密码！" showIcon />

      </div>

    </a-layout-content>
    <a-layout-footer>
      <CommonFooter />
    </a-layout-footer>
  </a-layout>
</template>

<script>
export default {
  head() {
    return {
      title: '登录',
    }
  },
  layout: 'empty',
  data() {
    return {
      loading: false,
      isLoginError: false,
      form: this.$form.createForm(this),
    };
  },
  methods: {
    onSubmit(e) {
      e.preventDefault();
      this.form.validateFields((err, values) => {
        if(err) return

        this.loading = true
        this.$auth
          .login({ data: values })
          .then((value) => {
              console.log(value.data["access"])
              localStorage.setItem("author", value.data["access"]);
            }, (reason) => this.loginFailed(reason))
          .finally(() => { this.loading = false })
      });
    },

    loginSuccess(value) {
      this.$notification.success({
        message: '成功',
        description: '欢迎回来！',
      })
    },

    loginFailed(reason) {
      console.log(reason)
      this.isLoginError = true
      this.$notification.error({
        message: '错误',
        description: ((reason.response || {}).data || {}).non_field_errors || '请求出现错误，请稍后再试！',
      })
    },
  },
};
</script>
