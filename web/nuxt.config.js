// https://nuxtjs.org/docs/configuration-glossary/configuration-server/

export default {
    ssr: false,

    server: {
        port: 3000,
        host: '0.0.0.0',
        timing: false
    },

    // Global page headers: https://go.nuxtjs.dev/config-head
    head: {
        title: '新生儿信息采集系统',
        titleTemplate: '%s - 新生儿信息采集系统',
        htmlAttrs: { lang: 'zh-cn' },
        meta: [
            { charset: 'utf-8' },
            { name: 'viewport', content: 'width=device-width, initial-scale=1' },
            { hid: 'description', name: 'description', content: '' },
            { name: 'format-detection', content: 'telephone=no' }
        ],
        link: [
            { rel: 'icon', type: 'image/x-icon', href: '/favicon.ico' },
        ],
    },

    // Global CSS: https://go.nuxtjs.dev/config-css
    css: [
        'bootstrap/dist/css/bootstrap.css',
        '~assets/css/index.less',
    ],

    // Plugins to run before rendering page: https://go.nuxtjs.dev/config-plugins
    plugins: [
        '@/plugins/antd-ui',
        '@/plugins/axios',
        '@/plugins/api',
    ],

    // Auto import components: https://go.nuxtjs.dev/config-components
    components: true,

    // Build Configuration: https://go.nuxtjs.dev/config-build
    build: {
        loaders: {
            less: {
                lessOptions: {
                    javascriptEnabled: true
                }
            }
        },
    },

    // Modules for dev and build (recommended): https://go.nuxtjs.dev/config-modules
    buildModules: [
        // https://github.com/nuxt-community/moment-module
        '@nuxtjs/moment',
        // '@nuxtjs/style-resources',
    ],

    // Modules: https://go.nuxtjs.dev/config-modules
    modules: [
        // https://axios.nuxtjs.org/
        '@nuxtjs/axios',
        // https://auth.nuxtjs.org/
        '@nuxtjs/auth-next',
    ],

    // Build Configuration: https://nuxtjs.org/docs/configuration-glossary/configuration-router
    router: {
        middleware: ['auth']
    },

    // =========================其他配置=================================

    // Axios module configuration: https://go.nuxtjs.dev/config-axios
    axios: {
        baseURL: process.env.BASE_API_URL || "http://localhost:8000/api/v1",
        // timeout: 3000,
    },

    // Auth module configuration: https://auth.nuxtjs.org/schemes/local
    auth: {
        strategies: {
            local: { 
                token: {
                    property: 'access', 
                },
                user: {
                    property: '',
                },
                endpoints: {
                    login: { url: '/token/', method: 'post' },
                    logout: false,
                    user: { url: '/users/selfinfo/', method: 'get' },
                }
            }
        },
        redirect: {
            login: '/login',
            logout: '/login',
            home: '/',
        }
    },

    // Moment module configuration: https://www.npmjs.com/package/@nuxtjs/moment
    moment: {
        locales: ['zh-cn']
    },

    // styleResources: {
    //     less: [
    //         'ant-design-vue/dist/antd.less',
    //     ]
    // },
}
