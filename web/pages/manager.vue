<template>
  <a-layout style="min-height: 100vh">
    <a-layout-header>
      <TopNav />
    </a-layout-header>
    <a-layout>
      <a-layout-sider class="bg-white" width="280">
        <a-menu class="border-end-0" mode="inline" :defaultSelectedKeys="[$route.matched[1].path]">
          <a-menu-item v-for="item in menuItems" :key="item.url">
            <NuxtLink :to="item.url">
              <a-icon :type="item.icon" />
              {{ item.name }}
            </NuxtLink>
          </a-menu-item>
        </a-menu>
      </a-layout-sider>
      <a-layout class="p-3">
        <a-layout-content
          :style="{
            background: '#fff',
            padding: '24px',
            margin: 0,
            minHeight: '280px',
          }"
        >
          <NuxtChild />
        </a-layout-content>
        <a-layout-footer class="text-center">Ant Design ©2021 Created by Ant UED</a-layout-footer>
      </a-layout>
    </a-layout>
  </a-layout>
</template>

<script>
export default {
  data() {
    return {
      menuItems: [
        { name: "用户管理", icon: "user", url: "/manager/users" },
        { name: "医院管理", icon: "gold", url: "/manager/hospitals" },
        { name: "角色管理", icon: "skin", url: "/manager/roles" },
      ],
    }
  },
  mounted() {
  }
}
</script>