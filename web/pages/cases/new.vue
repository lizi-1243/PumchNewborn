<template>
  <div class="m-3 bg-white">
    <a-page-header title="新建病例" @back="$router.push('/cases')" />

    <FormCase class="p-3" @submit="onSubmit" />
  </div>
</template>

<script>
export default {
  head() {
    return {
      title: '新建病例',
    }
  },

  methods: {
    // 创建病例
    onSubmit(data) {
      this.$router.push({
        name: 'cases-case_id',
        params: {
          case_id: data.id
        }
      })
    }
  },
}
</script>