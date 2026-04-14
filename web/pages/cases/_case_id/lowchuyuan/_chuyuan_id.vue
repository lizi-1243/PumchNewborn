<template>
  <a-card class="mt-3" title="出院表" :bordered="false">
    <div slot="extra">
      <a-button type="danger" @click="$router.push(`/cases/${$route.params.case_id}`)">返回</a-button>
    </div>

    <a-row>
      <a-col :md="24" :lg="{ span: 10, offset: 3 }">
        <FormLowChuyuan :pk="$route.params.chuyuan_id" @submit="onSubmit" />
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
  }
}
</script>
