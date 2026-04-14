<template>
  <a-row class="mb-3" type="flex" justify="space-between">
    <a-col class="fw-bold fs-5" :span="4">{{ topic }}列表</a-col>
    <a-col :span="4">
      <NuxtLink :to="`${$route.path}/new`">
        <a-button type="primary">添加{{ topic }}</a-button>
      </NuxtLink>
    </a-col>
  </a-row>
</template>

<script>
export default {
  props: {
    with_add: Boolean,
    topic: String,
  }
}
</script>