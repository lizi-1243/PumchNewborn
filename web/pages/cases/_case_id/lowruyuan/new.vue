<template>
  <a-card title="添加入院表" :bordered="false">
    <template slot="extra">
      <a-button type="danger" @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
    </template>

    <a-row>
      <a-col :md="24" :lg="{ span: 10, offset: 3 }">
        <FormLowRuyuan @submit="onSubmit" />
      </a-col>
    </a-row>
  </a-card>
</template>

<script>
export default {
  head() {
    return {
      title: "新建入院表",
    }
  },

  // transition: 'bounce',

  methods: {
    onSubmit(data) {
      console.log(1233123)
      this.$router.push({
        name: 'cases-case_id',
        params: {
          case_id: data.case_id
        }
      })
    }
  }
}
</script>

<style>
</style>
