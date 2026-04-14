<template>
  <div class="mx-3">
    <a-page-header class="my-3 bg-white" :title="'病例-' + caseInfo.number" @back="$router.push('/cases')">
      <a-descriptions size="small" :column="2">
        <a-descriptions-item label="病例类型">{{ caseInfo.type }}</a-descriptions-item>
        <a-descriptions-item label="所属医院">{{ caseInfo.hospital }}</a-descriptions-item>
        <a-descriptions-item label="创建者">{{ caseInfo.user }}</a-descriptions-item>
        <a-descriptions-item label="创建时间">{{ caseInfo.date_created }}</a-descriptions-item>
      </a-descriptions>
    </a-page-header>

    <NuxtChild :caseInfo="caseInfo"/>
  </div>
</template>

<script>
export default {
  // SEO
  head() {
    return {
      title: '病例-' + this.caseInfo.number,
    }
  },

  data() {
    return {
      caseInfo: {
        number: "",
        type: "",
        hospital: "",
        user: "",
        date_created: "",
      },
    };
  },

  async fetch() {
    this.$api.case.findOne(this.$route.params.case_id).then(
        (value) => this.caseInfo = value.data
    )
  },
};
</script>
