<template>
  <a-card class="m-3" :title="this.title+'列表'" hoverable >
    <template slot="extra">
      <!-- <a-auto-complete
        @select="onSelect"
        @search="onSearch"
        placeholder="搜索负责人(采集员)"
        style="width: 200px"
      >
        <template slot="dataSource">
          <a-select-option v-for="item in searchOpts" :key="item.number">{{ item.number }}</a-select-option>
        </template>
        <a-input-search />
      </a-auto-complete> -->

      <NuxtLink to="/users/new">
        <a-button class="ms-3" type="primary" icon="plus">新增{{this.title}}</a-button>
      </NuxtLink>
      <a-dropdown>
        <a-button type="primary" icon="plus" >
          导出
        </a-button>
        <a-menu slot="overlay">
          <a-menu-item @click="exportData(1)">晚期早产入院</a-menu-item>
          <a-menu-item @click="exportData(2)">晚期早产住院</a-menu-item>
          <a-menu-item @click="exportData(3)">晚期早产出院</a-menu-item>
          <a-menu-item @click="exportData(4)">极低早产入院</a-menu-item>
          <a-menu-item @click="exportData(5)">极低早产住院</a-menu-item>
          <a-menu-item @click="exportData(6)">极低早产出院</a-menu-item>
        </a-menu>
      </a-dropdown>
    </template>

    <a-table
      class="mx-3"
      :columns="columns"
      :data-source="caseList"
      :pagination="{
        total: caseSum,
        current: parseInt($route.query.page) || 1,
        pageSize: parseInt($route.query.size) || 10,
        showSizeChanger: true,
        showQuickJumper: true,
      }"
      :loading="loading"
      @change="onChange"
      rowKey="id"
    >
      <template slot="operation" slot-scope="text, record">
      <NuxtLink class="me-3" :to="{ name: 'users-user_id', params: { user_id: record.id, user: record} }">
          <a-button type="primary">详情</a-button>
        </NuxtLink>

        <a-popconfirm title="确定删除?" @confirm="onDelete(record.id)">
          <a-button type="danger">删除</a-button>
        </a-popconfirm>
      </template>
    </a-table>
  </a-card>

</template>


<script>
let columns = [
  { title: 'ID', dataIndex: 'id',},
  { title: '医院', dataIndex: 'hospital'},
  { title: '姓名', dataIndex: 'full_name'},
  { title: '性别', dataIndex: 'gender'},
  { title: 'email',dataIndex:'email'},
  { title: '操作', scopedSlots: { customRender: 'operation' } },
]

export default {
  // SEO
  head() {
    return {
      title: '病例列表',
    }
  },

  data() {
    return {
      title:'',
      columns,
      searchOpts: [],
      caseList: [],
      caseSum: 0,
      loading: false,
    }
  },

  watch: {
    '$route.query': '$fetch'
  },

  methods: {
    //2024.5.17导出数据功能
    exportData(index) {
      this.loading = true;
      let downloadAPI;
      let filename;
      // 获取当前时间
      const currentDate = new Date();

      // 格式化时间
      const formattedDate = currentDate.getFullYear() +
        ('0' + (currentDate.getMonth() + 1)).slice(-2) +
        ('0' + currentDate.getDate()).slice(-2) +
        ('0' + currentDate.getHours()).slice(-2) +
        ('0' + currentDate.getMinutes()).slice(-2);
      switch(index) {
        case 1:
          downloadAPI = this.$api.case.ruyuandownload();
          filename='晚期早产入院表_'+formattedDate
          break;
        case 2:
          downloadAPI = this.$api.case.zhuyuandownload();
          filename='晚期早产住院表_'+formattedDate
          break;
        case 3:
          downloadAPI = this.$api.case.chuyuandownload();
          filename='晚期早产出院表_'+formattedDate
          break;
        case 4:
          downloadAPI = this.$api.case.lowruyuandownload();
          filename='极低早产入院表_'+formattedDate
          break;
        case 5:
          downloadAPI = this.$api.case.lowzhuyuandownload();
          filename='极低早产住院表_'+formattedDate
          break;
        case 6:
          downloadAPI = this.$api.case.lowchuyuandownload();
          filename='极低早产出院表_'+formattedDate
          break;
        // 可以继续添加其他情况...
      }

      if (downloadAPI) {
        Promise.race([
          downloadAPI, // 文件下载的 Promise
          new Promise((resolve, reject) => {
            setTimeout(() => {
              reject(new Error('下载超时')); // 超时时的 Promise
            }, 120000); // 设置超时时间为 120 秒（单位为毫秒）
          })
        ]).then(res => {
          // 下载成功
          this.loading = false;
          this.excelData(res, filename);
          this.$message.success({content: '下载成功', key: 'reqKey'});
        }).catch(error => {
          // 下载失败或超时
          this.loading = false;
          this.$message.error({content: '下载超时', key: 'reqKey'})
        });
      }

    },
    //导出数据处理
    excelData(res,name){
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const contentDisposition = res.headers['Content-Disposition'];
      let filename = 'downloaded_file.xls'; // 默认文件名
      console.log(res)
      console.log(contentDisposition);
      if (contentDisposition) {
        const matches = /filename="(.+)"/.exec(contentDisposition);
        if (matches != null && matches[1]) {
          filename = matches[1];
        }
      }
      const link = document.createElement('a');
      link.href = url;
      link.setAttribute('download', name+'.xls'); // 使用从响应头中获取的文件名
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
    },
    // 搜索框检索
    onSearch(value) {
      if (value) {
        this.$api.case.find({ search: value }).then(
          (value) => {
            this.searchOpts = value.data.results
          }
        )
      }
    },

    // 搜索结果选中
    onSelect(value, option) {
      var opts = this.searchOpts
      for (var i in opts) {
        if (opts[i]['number'] == value) {
          this.$router.push({ name: 'cases-case_id', params: { case_id: opts[i]['id'] } })
          break
        }
      }
    },

    // 表格换页、过滤、排序
    onChange(pagination, filters, sorter) {
      var query = {}

      // 换页
      if (this.$route.query.page || pagination.current != 1) {
        query.page = pagination.current
      }

      // 每页显示数量
      if (this.$route.query.size || pagination.pageSize != 10) {
        query.size = pagination.pageSize
      }

      // 排序
      if (sorter.order) {
        query.ordering = `${sorter.order == 'ascend' ? '' : '-'}${sorter.columnKey}`
      }

      // 过滤
      for (const prop in filters) {
        if (filters[prop].length) {
          query[prop] = filters[prop].join()
        }
      }

      this.$router.push({ name: 'users', query })
    },


    onDelete(pk) {
      this.$message.loading({ content: '删除负责人中...', key: 'reqKey' });
      this.$api.case.deleteUser(pk).then(({ data }) => {
        this.$message.success({ content: '删除负责人成功!', key: 'reqKey' })
        this.$fetch()
      })
    }
  },

  async fetch() {
    if(this.$auth.user.role=='3'){
      this.$auth.logout()
      this.$notification.error({
        message: '错误',
        description: '请检查您的登录权限！',
      })
    }
    if(localStorage.getItem("Role")==1){
      this.title = "负责人"
    }
    else if(localStorage.getItem("Role")==2){
      this.title = "采集员"
    }
    // 列排序状态获取
    var sortField = null
    var sortDire = false
    if (this.$route.query.ordering) {
      if (this.$route.query.ordering[0] == '-') {
        sortField = this.$route.query.ordering.slice(1)
        sortDire = 'descend'
      } else {
        sortField = this.$route.query.ordering
        sortDire = 'ascend'
      }
    }

    for (const col of this.columns) {
      // 列过滤状态初始化
      if (this.$route.query[col.dataIndex]) {
        col.filtered = true
        col.filteredValue = this.$route.query[col.dataIndex].split(',')
      } else {
        col.filtered = undefined
        col.filteredValue = undefined
      }

      // 列排序状态初始化
      col.sortOrder = col.dataIndex == sortField ? sortDire : undefined
    }

    // 获取数据
    this.loading = true
    this.$api.case.findUsers(this.$route.query).then(
      (value) => {
        this.caseList = value.data.results
        this.caseSum = value.data.count
      }
    ).finally(() => {
      this.loading = false
    })
  }
}
</script>
