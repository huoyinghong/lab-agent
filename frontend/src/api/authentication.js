import service from '@/utils/request'


export function loginApi(data) {
  return service({
    url: '/api/authentication/login',
    method: 'post',
    data
  })
}