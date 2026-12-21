//Store token userinfo, get token userinfo, remove token userinfo
const TOKEN_KEY = 'token'
const USER_KEY = 'userInfo'

export function getToken(){
    return localStorage.getItem(TOKEN_KEY)
}
export function setToken(token) {
  localStorage.setItem(TOKEN_KEY, token)
}
export function removeToken() {
  localStorage.removeItem(TOKEN_KEY)
}
export function getUserInfo() {
  const str = localStorage.getItem(USER_KEY)
  return str ? JSON.parse(str) : null//json -> js
}
export function setUserInfo(userInfo) {
  localStorage.setItem(USER_KEY, JSON.stringify(userInfo))//js -> json
}
export function removeUserInfo() {
  localStorage.removeItem(USER_KEY)
}

export function logout(){
    removeToken()
    removeUserInfo()
}