<template></template>

<script>
export default {
   head() {
    return {
      title: '首页',
    }
  },
  beforeCreate() {
    var jump;
    switch (this.$auth.user.role) {
      case '1': 
        jump = '/hospitals';
        break;
      case '2':
        jump = '/users';
        break;
      case '3':
        jump = '/cases';
        break;
    }
    this.$router.replace(jump)
  },
};
</script>

