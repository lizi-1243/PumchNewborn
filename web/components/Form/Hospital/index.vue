<template>
  <a-form
    :form="form"
    :label-col="{ span: 5 }"
    :wrapper-col="{ span: 12 }"
    @submit="onSubmit"
    autocomplete="off"
  >
    <a-form-item label="医院名称">
      <a-input
        v-decorator="[
          'name',
          {
            rules: [{ required: true, message: '请输入医院名称!' }],
          },
        ]"
      />
    </a-form-item>

    <a-form-item label="地址">
      <a-input
        v-decorator="[
          'address',
          {
            rules: [],
          },
        ]"
      />
    </a-form-item>

    <a-form-item label="负责人">
      <a-input
        v-decorator="[
          'manager',
          {
            rules: [{ required: true, message: '请输入该医院项目负责人!' }],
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
    pk: [String, Number],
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