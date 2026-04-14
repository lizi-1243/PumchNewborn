<template>
  <div>
    <a-card class="mb-3" title="流程进度" hoverable>
      <a-steps :current="currentStep" progress-dot>
        <a-step title="创建病例">
          <template slot="description">
            <div>{{ tables.user }}</div>
            <div>{{ tables.date_created }}</div>
          </template>
        </a-step>

        <a-step title="已入院">
          <template
            slot="description"
            v-if="currentStep >= 1 && (tables.ruyuantable_set.length || tables.lowruyuantable_set.length)"
          >
            <div>胎龄：{{ gaToString(ruyuanDesc.ga) }}</div>
            <div>{{ ruyuanDesc.datetime }}</div>
          </template>
        </a-step>

        <a-step title="住院中">
          <template
            slot="description"
            v-if="currentStep >= 2 && (tables.zhuyuantable_set.length || tables.lowzhuyuantable_set.length) "
          >
            <div>第{{ zhuyuanDesc.days }}天</div>
            <div>{{ zhuyuanDesc.datetime }}</div>
          </template>
        </a-step>

        <a-step title="已出院">
          <template slot="description" v-if="currentStep >= 3">
            <div>{{ chuyuanDesc.final }}</div>
            <div>{{ chuyuanDesc.datetime }}</div>
          </template>
        </a-step>
      </a-steps>
    </a-card>

    <a-card title="登记表" hoverable>
      <a-dropdown slot="extra">
        <a-menu slot="overlay" @click="onAddTable">
          <a-menu-item key="ruyuan">入院表</a-menu-item>
          <a-menu-item key="zhuyuan">住院表</a-menu-item>
          <a-menu-item key="chuyuan">出院表</a-menu-item>
        </a-menu>

        <a-button type="primary" icon="plus">新增</a-button>
      </a-dropdown>

      <a-table
        rowKey="key"
        :columns="columns"
        :data-source="tableList"
        :pagination="{
        total: tableSum,
        current: parseInt($route.query.page) || 1,
        pageSize: parseInt($route.query.size) || 10,
        showSizeChanger: true,
        showQuickJumper: true,
      }"
        @change="onChange"
      >
        <template slot="type" slot-scope="text, record">
          <span
            class="position-relative dot ruyuan"
            v-if="record.type == 'ruyuan' || record.type == 'lowruyuan' "
            >入院表</span
          >
          <span
            class="position-relative dot zhuyuan"
            v-else-if="record.type == 'zhuyuan' || record.type == 'lowzhuyuan'"
            >住院表</span
          >
          <span
            class="position-relative dot chuyuan"
            v-else-if="record.type == 'chuyuan' || record.type == 'lowchuyuan'"
            >出院表</span
          >
        </template>

        <template slot="ga" slot-scope="text, record">{{
          gaToString(record.baby_ga)
        }}</template>

        <template slot="operation" slot-scope="text, record">
          <NuxtLink
            class="me-3"
            :to="`/cases/${$route.params.case_id}/${record.key}`"
          >
            <a-button type="primary">详情</a-button>
          </NuxtLink>

          <a-popconfirm title="确定删除?" @confirm="onDelete(record.key)">
            <a-button type="danger">删除</a-button>
          </a-popconfirm>
        </template>
      </a-table>
    </a-card>
  </div>
</template>

<script>
const columns = [
  { title: '类型', scopedSlots: { customRender: 'type' } ,
    filters: [{ text: '入院表', value: '入院表' }, { text: '住院表', value: '住院表' },{ text: '出院表', value: '出院表' }], filterMultiple: false,},
  { title: '日期', dataIndex: 'datetime'},
    // { title: '日期', dataIndex: 'datetime',sorter: true},
  { title: '第几天', dataIndex: 'days'},
    // { title: '第几天', dataIndex: 'days',sorter: true },
  { title: '胎龄', scopedSlots: { customRender: 'ga' } },
  { title: '体重(g)', dataIndex: 'baby_weight' },
  { title: '身长(cm)', dataIndex: 'baby_height' },
  { title: '头围(cm)', dataIndex: 'baby_head_circ' },
  { title: '操作', scopedSlots: { customRender: 'operation' } },
]

import gaMixin from "assets/js/mixin/gaMixin"

export default {
  mixins: [gaMixin],
  props: ['caseInfo'],
  data() {
    return {
      columns,

      tableSum: 0,
      loading: false,
      tables: {
        user: '',
        date_created: '',
        ruyuantable_set: [],
        zhuyuantable_set: [],
        chuyuantable_set: [],
        lowruyuantable_set: [],
        lowzhuyuantable_set: [],
        lowchuyuantable_set: [],
      },

    };
  },
  watch: {
    '$route.query': '$fetch'
  },
  computed: {
    tableList() {
      return [
        ...this.tables.ruyuantable_set,
        ...this.tables.zhuyuantable_set,
        ...this.tables.chuyuantable_set,
        ...this.tables.lowruyuantable_set,
        ...this.tables.lowzhuyuantable_set,
        ...this.tables.lowchuyuantable_set,
      ]
    },


    currentStep() {
      if (this.tables.chuyuantable_set.length || this.tables.lowchuyuantable_set.length ) { return 3 }
      if (this.tables.zhuyuantable_set.length || this.tables.lowzhuyuantable_set.length ) { return 2 }
      if (this.tables.ruyuantable_set.length || this.tables.lowruyuantable_set.length) { return 1 }
      return 0
    },

    ruyuanDesc() {
      var table;

      if(this.tables.ruyuantable_set.length){

         table = this.tables.ruyuantable_set[this.tables.ruyuantable_set.length - 1]
      }else {

       table = this.tables.lowruyuantable_set[this.tables.lowruyuantable_set.length - 1]
      }
      console.log(123)
      console.log(table)
      return {
        ga: table.baby_ga,
        datetime: table.datetime
      }
    },

    zhuyuanDesc() {
      var table ;
      if(this.tables.zhuyuantable_set.length){
         table = this.tables.zhuyuantable_set[this.tables.zhuyuantable_set.length - 1]
      }else {
       table = this.tables.lowzhuyuantable_set[this.tables.lowzhuyuantable_set.length - 1]
      }
      return {
        days: table.days,
        datetime: table.datetime
      }
    },

    chuyuanDesc() {
      var table ;
      if(this.tables.chuyuantable_set.length){
        table = this.tables.chuyuantable_set[this.tables.chuyuantable_set.length - 1]
      }else {
      table = this.tables.lowchuyuantable_set[this.tables.lowchuyuantable_set.length - 1]
      }
      return {
        final: table.final,
        datetime: table.datetime
      }
    },
  },

  methods: {
      /**
       * 2024.1.15 添加极低早产儿功能 by Liuw
       * @param key
       */
    onAddTable({ key }) {
      var data = {}
      var table = {}

      console.log('addtable.')
      console.log(this.caseInfo.type)
      if (this.tableList.length) {
        console.log(this.tableList.length)
        table = this.tableList[this.tableList.length - 1]
      } else {
        //跳转页面判断病理类型
        if(this.caseInfo.type == '极低早产'){
          console.log('极低早产儿页面')
          this.$router.push({
            name: `cases-case_id-low${key}-new`,
            params: {
              case_id: this.$route.params.case_id
            }
          })

        }else {
        this.$router.push({
          name: `cases-case_id-${key}-new`,
          params: {
            case_id: this.$route.params.case_id
          }
        })
        }
        return
      }

      if (key == 'zhuyuan') {
        data.days = this.tables.zhuyuantable_set.length ? table.days + 1 : 1
        data.baby_ga = this.tables.zhuyuantable_set.length ? table.baby_ga + 1 : table.baby_ga
        data[`date_${key}`] = this.tables.zhuyuantable_set.length ? this.$moment(table.datetime).add({ days: 1 }) : this.$moment(table.datetime)
      } else {
        data.days = table.days
        data.baby_ga = table.baby_ga
        data[`date_${key}`] = this.$moment(table.datetime)
      }


      data.baby_ga_week = this.calGaWeek(data.baby_ga)
      data.baby_ga_day = this.calGaDay(data.baby_ga)
      data.baby_weight = table.baby_weight
      data.baby_height = table.baby_height
      data.baby_head_circ = table.baby_head_circ

      console.log(data)
        //跳转页面判断病理类型
        if(this.caseInfo.type == '极低早产'){
          console.log('极低早产儿页面')
          this.$router.push({
            name: `cases-case_id-low${key}-new`,
            params: {
              case_id: this.$route.params.case_id
            }
          })

        }else{
      this.$router.push({
        name: `cases-case_id-${key}-new`,
        params: {
          case_id: this.$route.params.case_id,
          data: data,
        }
      })
        }
    },

    onDelete(key) {
      this.$message.loading({ content: '登记表删除中...', key: 'reqKey' });
      this.$api.case.deleteTable(key).then(({ data }) => {
        this.$message.success({ content: '删除成功!', key: 'reqKey' })
        this.$fetch()
      })
    },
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
      console.log(query)
      this.$router.push({ name: 'cases-case_id', query })
    },
  },

  async fetch() {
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

    this.loading = true
    this.$api.case.findTables(this.$route.params.case_id).then(
      (value) => {
        this.tables = value.data;

      }
    )
  },

};
</script>

<style lang="less" scoped>
.dot {
  &::before {
    content: "";
    width: 8px;
    height: 8px;
    position: absolute;
    top: 50%;
    transform: translate(-150%, -50%);
    border-radius: 4px;
  }
  &.ruyuan {
    &::before {
      background: #1890ff;
    }
  }

  &.zhuyuan {
    &::before {
      background: #52c41a;
    }
  }

  &.chuyuan {
    &::before {
      background: #6c757d;
    }
  }
}
</style>
