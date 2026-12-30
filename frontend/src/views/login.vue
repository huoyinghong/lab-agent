<template>
    <div class="login-container">
        <div class="login-box">
            <h1 style="text-align: center; font-size: 22px; margin-bottom: 20px;">Agentic Laboratory Booking System</h1>

            <el-form ref="formRef" :model="form" :rules="rules" label-width="0px" style="max-width: 100%"
                @keyup.enter="login">
                <el-form-item prop="username">
                    <el-input v-model="form.username" placeholder="Please enter your username"
                        :prefix-icon="User"></el-input>
                </el-form-item>
                <el-form-item prop="password">
                    <el-input v-model="form.password" type="password" placeholder="Please enter your password"
                        :prefix-icon="Lock" show-password></el-input>
                </el-form-item>
                <div>
                    <el-button type="primary" size="large" style="width: 100%;" @click="login"
                        :loading="loadingValue">Login</el-button>
                </div>
                <div style="text-align: right; margin-top: 20px;">
                    <router-link to="/register" style="color: var(--el-color-primary);"> Don't have an account?
                        Register</router-link>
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
import { loginApi } from '@/api/authentication';
import { useUser } from '@/utils/user';

const { saveLoginData } = useUser()

const form = reactive({
    username: '',
    password: ''
})

const formRef = ref();

const rules = {
    username: [
        { required: true, message: 'Please enter your username', trigger: 'blur' }
    ],
    password: [
        { required: true, message: 'Please enter your password', trigger: 'blur' }
    ]
}


const loadingValue = ref(false);

const login = async () => {
    const valid = await formRef.value.validate().catch(() => false)//validate the form first do not submit request if fail
    if (!valid) return


    loadingValue.value = true;

    try {
        const res = await loginApi(form);

        if (res.code === 200) {
            saveLoginData(res.data);
            ElMessage.success('Login successful!');
            router.push('/manager/home');
        }
    }
    finally { loadingValue.value = false; }
}

</script>

<style>
.login-container {
    height: 100vh;
    display: flex;
    justify-content: center;
    align-items: center;
}

.login-box {
    width: 550px;
    border-radius: 8px;
    box-shadow: 0 8px 12px rgba(0, 0, 0, 0.1);
    padding: 30px;
    background-color: white;
}
</style>