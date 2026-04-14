<template>
  <a-config-provider :locale="locale">

    <a-layout>


      <a-layout-sider
        class="shadow-sm"
        v-model="collapsed"
        :style="{ height: '100vh', position: 'fixed', left: 0 }"
        :width="asideWidth"
        theme="light"
        collapsible
      >
        <CommonLogo class="logo" type="base" />
        <a-menu
          :class="{ 'border-end-0': !collapsed }"
          mode="inline"
          v-model="menuCurrent"
          @click="onClick"
        >
          <!-- <a-menu-item v-for="item in menuItems" :key="item.url">
            <a-icon :type="item.icon" />
            <span>{{ item.name }}</span>
          </a-menu-item> -->

          <a-menu-item :key="menuItems[0].url" v-if="this.Role==1">
            <a-icon :type="menuItems[0].icon" />
            <span>{{ menuItems[0].name }}</span>
          </a-menu-item>

          <a-menu-item :key="menuItems[1].url" v-if="this.Role==1">
            <a-icon :type="menuItems[1].icon" />
            <span>{{ menuItems[1].name }}</span>
          </a-menu-item>

          <a-menu-item :key="menuItems[2].url" v-if="this.Role==2">
            <a-icon :type="menuItems[2].icon" />
            <span>{{ menuItems[2].name }}</span>
          </a-menu-item>

          <a-menu-item :key="menuItems[3].url" v-if="this.Role==3">
            <a-icon :type="menuItems[3].icon" />
            <span>{{ menuItems[3].name }}</span>
          </a-menu-item>




        </a-menu>
      </a-layout-sider>

      <a-layout class="main-area" :style="{ marginLeft: asideWidth + 'px' }">
        <a-layout-header class="shadow-sm">
          <div :style="{ float: 'right' }">
            <a-dropdown placement="bottomCenter">
              <span>
                <a-icon class="me-2" type="user" />
                {{ $auth.user.full_name }}
              </span>
              <a-button type="link" icon="user"></a-button>
              <a-menu slot="overlay">
                <a-menu-item @click="$auth.logout()">
                  <a-icon class="me-2" type="logout" />退出登录
                </a-menu-item>
              </a-menu>
            </a-dropdown>
          </div>
        </a-layout-header>

        <a-layout-content :style="{ minHeight: 'calc(100vh - 147px)' }">
          <Nuxt />
        </a-layout-content>

        <a-layout-footer>
          <CommonFooter />
        </a-layout-footer>
      </a-layout>
    </a-layout>
  </a-config-provider>

</template>

<script>
import zhCN from 'ant-design-vue/lib/locale-provider/zh_CN';

export default {
  data() {
    return {
      locale: zhCN,
      Role:'',

      collapsed: false,
      menuItems: [
        { name: "医院管理", icon: "home", url: "/hospitals" },
        { name: "负责人管理", icon: "user", url: "/users" },
        { name: "采集员管理", icon: "user", url: "/users" },
        { name: "病例管理", icon: "database", url: "/cases" },
      ]
    };
  },
  computed: {
    asideWidth() {
      return this.collapsed ? 80 : 240
    },

    menuCurrent() {
      var res = []
      for (var item of this.menuItems) {
        if (this.$route.path.indexOf(item.url) === 0) {
          res.push(item.url)
        }
      }
      return res
    },
  },
  methods: {
    onClick({ key }) {
      this.$router.push(key)
    }
  },
  async fetch() {

    console.log(this.$auth.user.role)
    localStorage.setItem("Role",this.$auth.user.role)
    this.Role = this.$auth.user.role
    console.log("Role",localStorage.getItem("Role"))

      this.$notification.success({
        message: '成功',
        description: '欢迎回来！',
      })



  }
};
</script>

<style lang="less" scoped>
.logo {
  height: 64px;
  width: 100%;
  padding: 6px;
}

.main-area {
  min-height: "100vh";
  transition: all 0.2s;
}
</style>
