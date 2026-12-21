<template>
  <div>
    <el-container style="min-height: 100vh">


      <el-header
        style="
          display: flex;
          align-items: center;
          border-bottom: 1px solid #ddd;
          background-color: #fff;
        ">

        <div style="flex: 1; display: flex; align-items: center; font-size: 24px; font-weight: bold">
            <img style="width: 40px;" src="@/assets/imgs/logo.png" alt="">
            <div style="margin-left: 5px">Laboratory Booking System</div>
        </div>

        <div style="display: flex; align-items: center">
            <el-dropdown>
                <div style="display: flex; align-items: center; cursor: pointer">
                <div style="margin-left: 3px">User</div>
                </div>
                <template #dropdown>
                <el-dropdown-menu>
                    <el-dropdown-item @click="handleLogout">Logout</el-dropdown-item>
                </el-dropdown-menu>
                </template>
            </el-dropdown>
        </div>
      </el-header>


      <el-container>
        <el-aside width="240px">
          <el-menu router style="height: 100%" default-active="/manager/home">
            <el-menu-item index="/manager/home">
              <el-icon><icon-menu /></el-icon>
              <span>Dashboard</span>
            </el-menu-item>
            <el-menu-item index="/manager/lab">
              <el-icon><House /></el-icon>
              <span>Laboratory Management</span>
            </el-menu-item>
            <el-menu-item index="/manager/equ">
              <el-icon><Setting /></el-icon>
              <span>Equipment Management</span>
            </el-menu-item>
            <el-menu-item index="/manager/user">
              <el-icon><User /></el-icon>
              <span>User Management</span>
            </el-menu-item>
          </el-menu>
        </el-aside>
        <el-main>
          <router-view />
        </el-main>
      </el-container>


    </el-container>
  </div>
</template>

<script setup>
import { Menu as IconMenu, House, Setting, User } from '@element-plus/icons-vue'
import router from '@/router'
import { logout } from '@/utils/authentication';

const handleLogout = () => {
    logout();
    router.push('/login');
}
</script>