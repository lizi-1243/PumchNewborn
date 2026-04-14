<template>
  <div class="m-3 bg-white">
    <a-page-header :title="'新建' + this.title" @back="$router.push('/users')" />

    <a-form :form="form" :label-col="{ md: 24, lg: 6 }" :wrapper-col="{ md: 24, lg: 10 }" @submit.prevent="onSubmit"
      autocomplete="off">
      <a-form-item label="用户名">
        <a-input v-decorator="[
          'username',
          {
            rules: [
              { required: true, message: '请输入用户名！' },
            ]
          }]" placeholder="请输入您的用户名" />
      </a-form-item>

      <a-form-item label="姓氏">
        <a-input v-decorator="[
          'last_name',
          {
            rules: [
              { required: true, message: '请输入姓氏！' },
            ]
          }]" placeholder="请输入您的姓氏" />
      </a-form-item>

      <a-form-item label="名字">
        <a-input v-decorator="[
          'first_name',
          {
            rules: [
              { required: true, message: '请输入名字！' },
            ]
          }]" placeholder="请输入您的名字" />
      </a-form-item>

      <a-form-item label="密码">
        <a-input type="password" v-decorator="[
          'password',
          {
            rules: [
              { required: true, message: '请输入密码！' },
            ]
          }]" placeholder="请输入密码" />
      </a-form-item>


      <a-form-item label="所属医院" v-if="this.role == '2'">
        <a-select :allowClear="true" style="width: 100%" placeholder="请输入负责人所属医院" @popupScroll="popupScroll" v-decorator="['hospital_id', {
          rules: [
            { required: true, message: '请输入负责人所属医院！' },
          ]
        }]">
          <a-select-option v-for="item in this.hospital.data" :key="item.id" :value="item.id">
            {{ item.name }}
          </a-select-option>
        </a-select>
      </a-form-item>

      <a-form-item label="所属医院" v-if="this.role == '3'">
        <a-select :allowClear="true" style="width: 100%" placeholder="请输入采集员所属医院" v-decorator="['hospital_id', {
          rules: [
            { required: true, message: '请输入采集员所属医院！' },
          ]
        }]">
          <a-select-option :value=this.$auth.user.hospital_id>{{ this.$auth.user.hospital }}</a-select-option>
        </a-select>
      </a-form-item>


      <a-form-item label="电子邮箱">
        <a-input v-decorator="[
          'email',
          {
            rules: [
              { required: true, message: '请输入电子邮箱！' },
            ]
          }]" placeholder="请输入电子邮箱" />
      </a-form-item>

      <a-form-item label="性别">
        <a-input v-decorator="[
          'gender',
          {
            rules: [
              { required: true, message: '请输入性别！' },
            ]
          }]" placeholder="请输入您的性别" />
      </a-form-item>

      <a-form-item label="电话">
        <a-input v-decorator="[
          'phone',
          {
            rules: [
              { required: true, message: '请输入联系电话！' },
            ]
          }]" placeholder="请输入您的联系电话" />
      </a-form-item>

      <a-form-item label="管理人员" v-if="false">
        <a-radio-group v-decorator="[
          'is_superuser',
          {
            rules: [
              { required: true, message: '是否为管理人员' },
            ]
          }]">
          <a-radio v-for="item in options.type" :key="item" :value="item">{{ item }}</a-radio>
        </a-radio-group>
      </a-form-item>

      <a-form-item label="是否活跃" v-if="false">
        <a-radio-group v-decorator="[
          'is_active',
          {
            rules: [
              { required: true, message: '请选择用户是否活跃' },
            ]
          }]">
          <a-radio v-for="item in options.type" :key="item" :value="item">{{ item }}</a-radio>
        </a-radio-group>
      </a-form-item>

      <a-form-item label="是否是超级用户" v-if="false">
        <a-radio-group v-decorator="[
          'is_superuser',
          {
            rules: [
              { required: true, message: '请选择是否为超级用户' },
            ]
          }]">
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
      options,
      role: '',
      hospital: {
        data: [],
        page: 1,
        count: 10,
        loadding: false,
      },
    };
  },


  beforeCreate() {
    this.form = this.$form.createForm(this, { name: 'form_case' })
  },


  methods: {
    // 创建病例
    onSubmit(e) {
      this.form.getFieldDecorator('role')
      this.form.setFieldsValue({
        role: this.role
      })
      this.form.validateFields((err, values) => {
        // if (err) {
        //   this.$message.error({ content: '表单校验失败，请重新检查所填信息！' })
        //   return
        // }
        console.log(values)


        if (this.role == '2') this.$message.loading({ content: '创建负责人中...', key: 'reqKey' })
        else if (this.role == '3') this.$message.loading({ content: '创建采集员中...', key: 'reqKey' })

        this.$api.case.createUser(values).then((value) => {
          if (this.role == '2') this.$message.success({ content: '创建负责人成功!', key: 'reqKey' })
          else if (this.role == '3') this.$message.success({ content: '创建采集员成功!', key: 'reqKey' })
          this.$emit('submit', value.data)
          this.$router.push('/users')
        })
      })
    },

    // 动态加载医院数据
    popupScroll(e) {
      const { clientHeight, scrollHeight, scrollTop } = e.target;

      console.log(clientHeight, scrollHeight, scrollTop);
      if (clientHeight + scrollTop > scrollHeight - 100 && !this.hospital.loadding) {
        
        console.log(this.hospital.count);
        console.log(this.hospital.page * 10 < this.hospital.count);
        console.log(!this.hospital.loadding);
        if (this.hospital.page * 10 < this.hospital.count && !this.hospital.loadding) {

          console.log("pingqiu");
          this.hospital.loadding = true;
          this.$api.case.findHospitals({page: this.hospital.page + 1}).then(
            (value) => {
              var obj = {};
              var arr = value.data.results;
              for (var i = 0; i < arr.length; i++) {
                var obj = {};
                obj.id = arr[i].id;
                obj.name = arr[i].name;
                this.hospital.data.push(obj);
              }
            }
          ).finally(() => {
            this.hospital.loadding = false;
            this.hospital.page += 1;
          })
        }
      }
    }

  },
  async fetch() {
    if (this.$auth.user.role == '3') {
      this.$auth.logout()
      this.$notification.error({
        message: '错误',
        description: '请检查您的登录权限！',
      })
    }
    if (localStorage.getItem("Role") == 1) {
      this.title = "负责人";
      this.role = '2';
    }
    else if (localStorage.getItem("Role") == 2) {
      this.title = "采集员";
      this.role = '3';
    }

    this.$api.case.findHospitals({page: this.hospital.page}).then(
      (value) => {
        this.hospital.count = value.data.count;
        var obj = {};
        var arr = value.data.results;
        this.cityList = [];
        for (var i = 0; i < arr.length; i++) {
          var obj = {};
          obj.id = arr[i].id;
          obj.name = arr[i].name;
          this.cityList.push(obj);
        }
        console.log(this.cityList)
        this.hospital.data = this.cityList
      }
    )
  }
}
</script>