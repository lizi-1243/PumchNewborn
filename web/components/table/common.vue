<template>
  <a-table
    rowKey="id"
    :columns="columns"
    :data-source="data"
    :pagination="pagination"
    :loading="loading"
    @change="handleTableChange"
  >
    <template slot="operation" slot-scope="text, record">
      <NuxtLink :to="`${$route.path}/${record.id}`">
        <a-button type="primary">详情</a-button>
      </NuxtLink>
      <a-divider type="vertical" />
      <a-popconfirm v-if="data.length" title="确定删除?" @confirm="onDelete(record.id)">
        <a-button type="danger">删除</a-button>
      </a-popconfirm>
    </template>
  </a-table>
</template>

<script>

export default {
  props: {
    model: { type: String, required: true },
    columns: { type: Array, required: true },
  },
  data() {
    return {
      loading: false,
      pagination: {
        total: 0,
        current: 1,
        pageSize: 10,
      },
      data: [],
    }
  },
  methods: {
    fetchData() {
      this.loading = true
      var params = {
        page: this.pagination.current
      }

      this.$api.getList(this.model, params).then(({ data }) => {
        this.data = data.results
        this.pagination.total = data.count
      }).finally(() => {
        this.loading = false
      })
    },

    handleTableChange(pagination, filters, sorter) {
      this.pagination = pagination
      this.fetchData()
    },

    onDelete(pk) {
      const reqKey = "reqKey"
      this.$message.loading({ content: '请求中...', key: reqKey });
      this.$api.delete(this.model, pk).then(({ data }) => {
        this.$message.success({ content: '删除成功!', key: reqKey, duration: 2 })
        this.fetchData()
      })
    }
  },
  mounted() {
    this.fetchData()
  },

}
</script>