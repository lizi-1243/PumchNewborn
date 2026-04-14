<template>
  <a-form
    :form="form"
    :label-col="{ span: 5 }"
    :wrapper-col="{ span: 12 }"
    @submit="handleSubmit"
    autocomplete="off"
  >
    <a-form-item label="用户名">
      <a-input
        v-decorator="[
          'username',
          {
            rules: [{ required: true, message: '请输入用户名!' }],
          },
        ]"
      />
    </a-form-item>

    <a-form-item label="密码">
      <a-input-password
        v-decorator="[
          'password',
          {
            rules: [{ required: true, message: '请输入密码!' }],
          },
        ]"
      />
    </a-form-item>

    <a-form-item class="mb-0" label="姓名" required>
      <a-row :gutter="24">
        <a-col :span="12">
          <a-form-item>
            <a-input
              v-decorator="[
                'first_name', { rules: [{ required: true, message: '请输入姓氏!' }], },
              ]"
              placeholder="姓"
            />
          </a-form-item>
        </a-col>
        <a-col :span="12">
          <a-form-item>
            <a-input
              v-decorator="[
                'last_name', { rules: [{ required: true, message: '请输入名称!' }], },
              ]"
              placeholder="名"
            />
          </a-form-item>
        </a-col>
      </a-row>
    </a-form-item>

    <a-form-item label="所属医院">
      <a-input
        v-decorator="[
          'hospital',
          {
            rules: [{ required: true, message: '请输入用户名!' }],
          },
        ]"
      />
    </a-form-item>

    <a-form-item label="联系电话">
      <a-input
        v-decorator="[
          'phone',
          {
            rules: [],
          },
        ]"
      />
    </a-form-item>

    <a-form-item :wrapper-col="{ span: 12, offset: 5 }">
      <a-button type="primary" html-type="submit">{{ text }}</a-button>
    </a-form-item>
  </a-form>
</template>

<script>

export default {
  props: {
    pk: String,
  },
  data() {
    return {
      model: "hospitals",

      form: this.$form.createForm(this),
    };
  },
  computed: {
    text() {
      return this.pk ? '保存' : '提交'
    },
    action() {
      return this.pk ? this.update : this.create
    },
  },
  methods: {
    // ...formFunction,

  },
  mounted() {
    this.init()
  }
};
</script>