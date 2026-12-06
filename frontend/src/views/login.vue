<template>
    <div class="login-container">
        <div class="login-box">
            <h1 style="text-align: center; font-size: 22px; margin-bottom: 20px;">Agentic Laboratory Booking System</h1>

            <el-form :model="form" label-width="auto" style="max-width: 600px">
                <el-form-item label="Username">
                    <el-input v-model="form.username" placeholder="Please enter your username" :prefix-icon="User"></el-input>
                </el-form-item>
                <el-form-item label="Password">
                    <el-input v-model="form.password" type="password" placeholder="Please enter your password" :prefix-icon="Lock" show-password></el-input>
                </el-form-item>
                <div>
                    <el-button type="primary" size="large" style="width: 100%;" @click="login" :loading="loadingValue">Login</el-button>
                </div>
                <div style="text-align: right; margin-top: 20px;">
                    <a href="/register" style="color: var(--el-color-primary);"> Don't have an account? Register</a>
                </div>
            </el-form>

        </div>
    </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { Lock, User } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus';
import router from '@/router';

const form = reactive({
    username: '',
    password: ''
})

const loadingValue = ref(false);

const login = async () => {
    loadingValue.value = true;
    await setTimeout(() => {
        loadingValue.value = false;
        ElMessage.success('Login successful!');
        router.push('/manager/home');
    }, 2000);
}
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