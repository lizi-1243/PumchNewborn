<template>
  <a-card title="入院表" :bordered="false">
    <template slot="extra">
      <a-button type="danger" @click="$router.push(`/cases/${$route.params.case_id}`)">返回</a-button>
    </template>

    <a-row>
      <a-col :md="24" :lg="{ span: 10, offset: 3 }">
        <FormLowRuyuan :pk="$route.params.ruyuan_id" @submit="onSubmit" />
      </a-col>
    </a-row>
  </a-card>
</template>

<script>
export default {
  head() {
    return {
      title: "入院表详情",
    }
  },

  methods: {
    onSubmit(data) {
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
