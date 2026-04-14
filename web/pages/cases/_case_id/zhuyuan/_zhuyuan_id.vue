<template>
  <div>
    <a-card class="mt-3" title="住院表" :bordered="false">
      <div slot="extra">
        <a-button type="danger" @click="$router.push(`/cases/${$route.params.case_id}`)">返回</a-button>
      </div>
      
      <a-row>
        <a-col :md="24" :lg="{ span: 10, offset: 3 }">
          <FormZhuyuan :pk="$route.params.zhuyuan_id" @submit="onSubmit" />
        </a-col>

        <a-col :md="24" :lg="{ span: 6, offset: 3 }">
          <a-affix :offset-top="120">
            <a-anchor>
              <a-anchor-link href="#" title="基本信息" />
              <a-anchor-link href="#enteral-nutrition" title="肠内营养" />
              <a-anchor-link href="#parenteral-nutrition" title="肠外营养" />
              <a-anchor-link href="#laboratory-test" title="化验" />
              <a-anchor-link href="#examinations" title="检查" />
            </a-anchor>
          </a-affix>

          <a-back-top />
        </a-col>
      </a-row>
    </a-card>
  </div>
</template>

<script>

export default {
  head() {
    return {
      title: "住院表详情",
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