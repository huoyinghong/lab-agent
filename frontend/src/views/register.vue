<template>
    <div class="login-container">
        <div class="login-box">
            <h1 style="text-align: center; font-size: 22px; margin-bottom: 20px;">Agentic Laboratory Booking System</h1>

            <el-form :model="form" label-width="auto" style="max-width: 600px">
                <el-form-item>
                    <el-input v-model="form.username" placeholder="Please enter your username" :prefix-icon="User"></el-input>
                </el-form-item>
                <el-form-item >
                    <el-input v-model="form.password" type="password" placeholder="Please enter your password" :prefix-icon="Lock" show-password></el-input>
                </el-form-item>
                 <el-form-item>
                    <el-input v-model="form.confirmPassword" type="password" placeholder="Please confirm your password" :prefix-icon="Lock" show-password></el-input>
                </el-form-item> 
                <div>
                    <el-button type="primary" size="large" style="width: 100%;">Sign Up</el-button>
                </div>
                <div style="text-align: right; margin-top: 20px;">
                    <a href="/login" style="color: var(--el-color-primary);">Already have an account? Login</a>
                </div>
            </el-form>

        </div>
    </div>
</template>

<script setup>
import { reactive } from 'vue'
import { Lock, User } from '@element-plus/icons-vue'
import { el } from 'element-plus/es/locales.mjs';
import { ElMessage } from 'element-plus';

const form = reactive({
    username: '',
    password: '',
    confirmPassword: ''
})



</script>

<style>
.login-container {
    height: 100vh; 
    display: flex; 
    justify-content: center; 
    align-items: center;
}
.login-box  {
    width: 550px;
    border-radius: 8px; 
    box-shadow: 0 8px 12px rgba(0, 0, 0, 0.1);
    padding: 30px;
    background-color: white;
}
</style>