import { notification } from "ant-design-vue"

export default function ({ $axios }) {

    // 请求拦截器
    $axios.onRequest((config) => {
        return config;
    })

    // 响应拦截器
    $axios.onResponse((response) => {

        return response;
    })

    // 错误拦截器
    $axios.onError((error) => {
        if (!error.response) {
            notification.error({ message: "错误", description: "与服务器连接失败！" })
        }
    })
}