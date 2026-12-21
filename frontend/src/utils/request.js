import axios from 'axios'
import { getToken, logout } from './authentication'
import { ElMessage } from 'element-plus'
import router from '@/router'

const service = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 30000
})

//request interceptor
service.interceptors.request.use(
  (config) => {
    const token = getToken()
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (err) => {return Promise.reject(err)}
)

//response interceptor
service.interceptors.response.use(
  (res) => {
    const data = res.data
    if (data.code !== 200) {
      ElMessage.error(data.message || 'Request failed')
      if (data.code === 401) {
        logout()
        router.push('/login')
        return Promise.reject(data)
      }
    }
    return data
  },
  (err) => {
    if (err.response) {
      const httpStatusCode = err.response.status
      if (httpStatusCode === 401) {
        ElMessage.error('Session has expired. Please log in again')
        logout()
        router.push('/login')
      } else {
        ElMessage.error(err.response.data?.message || 'Request failed')
      }
    } else {
      ElMessage.error('Network error. Please check backend service')
    }
    return Promise.reject(err)
  }
)

export default service