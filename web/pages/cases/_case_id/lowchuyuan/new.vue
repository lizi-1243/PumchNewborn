<template>
  <a-card class="mt-3" title="添加出院表" :bordered="false">
    <div slot="extra">
      <a-button type="danger" @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </div>

    <a-row>
      <a-col :md="24" :lg="{ span: 10, offset: 3 }">
        <FormLowChuyuan ref="chuyuan" @submit="onSubmit" />
      </a-col>
    </a-row>
  </a-card>
</template>

<script>
export default {
  head() {
    return {
      title: "新建出院表",
    }
  },

  // transition: 'bounce',

  methods: {
    onSubmit(data) {
      this.$router.push({
        name: 'cases-case_id',
        params: {
          case_id: data.case_id
        }
      })
    }
  },

  mounted() {
    this.$refs.chuyuan.form.setFieldsValue(this.$route.params.data)
  }
}
</script>

<style>
</style>
