<template>
  <div>
    <a-card class="mt-3" title="添加住院表" :bordered="false">
      <div slot="extra">
        <a-button type="danger" @click="$router.push(`/cases/${$route.params.case_id}`)">取消</a-button>
      </div>

      <a-row>
        <a-col :md="24" :lg="{ span: 10, offset: 3 }">
          <FormLowZhuyuan ref="zhuyuan" @submit="onSubmit" />
        </a-col>

        <a-col :md="24" :lg="{ span: 6, offset: 3 }">
          <a-affix :offset-top="120">
            <a-anchor>
              <a-anchor-link href="#enteral-nutrition" title="肠内营养" />
              <a-anchor-link href="#parenteral-nutrition" title="肠外营养" />
              <a-anchor-link href="nutritional-metabolism" title="营养代谢性相关评估" />
              <a-anchor-link href="#infect" title="感染" />
              <a-anchor-link href="#system-therapy" title="呼吸循环系统治疗" />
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
      title: "新建住院表",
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
    this.$refs.zhuyuan.form.setFieldsValue(this.$route.params.data)
  }
}
</script>
