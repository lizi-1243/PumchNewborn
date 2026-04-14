import ruyuanModule from "./ruyuan"
import zhuyuanModule from "./zhuyuan"
import chuyuanModule from "./chuyuan"
import lowruyuanModule from "./lowruyuan"
import lowzhuyuanModule from "./lowzhuyuan"
import lowchuyuanModule from "./lowchuyuan"
export default $axios => ({
    ruyuan: ruyuanModule($axios),
    zhuyuan: zhuyuanModule($axios),
    chuyuan: chuyuanModule($axios),
    lowruyuan:lowruyuanModule($axios),
    lowzhuyuan:lowzhuyuanModule($axios),
    lowchuyuan: lowchuyuanModule($axios),
    find: (params = {}) => $axios({
        url: "/cases/",
        method: 'get',
        params,
    }),

    findUsers: (params = {}) => $axios({
        url: "/users/",
        method: 'get',
        params,
    }),

    findHospitals: (params = {}) => $axios({
        url: "/hospitals/",
        method: 'get',
        params,
    }),

    findOne(id, params = {}) {
        return $axios({
            url: `/cases/${id}/`,
            method: 'get',
            params,
        })
    },

    findTables(id) {
        return $axios({
            url: `/cases/${id}/tables/`,
            method: 'get',
        })
    },
    create(data) {
        return $axios({
            url: "/cases/",
            method: 'post',
            data
        })
    },

    createUser(data) {
        return $axios({
            url: "/users/",
            method: 'post',
            data
        })
    },

    updateUser(id, data) {
        return $axios({
            url: `/users/${id}/`,
            method: 'put',
            data,
        })
    },

    createHospital(data) {
        return $axios({
            url: "/hospitals/",
            method: 'post',
            data
        })
    },

    updateHospital(id, data) {
        return $axios({
            url: `/hospitals/${id}/`,
            method: 'put',
            data,
        })
    },

    update(id, data) {
        return $axios({
            url: `/cases/${id}/`,
            method: 'put',
            data,
        })
    },

    delete(id) {
        return $axios({
            url: `/cases/${id}/`,
            method: 'delete',
        })
    },
    deleteTable(tableKey) {
        return $axios({
            url: `/${tableKey}/`,
            method: 'delete',
        })
    },
    deleteHospital(id) {
        return $axios({
            url: `/hospitals/${id}/`,
            method: 'delete',
        })
    },
    deleteUser(id) {
        return $axios({
            url: `/users/${id}/`,
            method: 'delete',
        })
    },
    ruyuandownload(){
      return $axios({
        url: 'ruyuan/download/',
        method: 'get',
        responseType:'blob'
      })

    },
    zhuyuandownload(){
        return $axios({
            url: 'zhuyuan/download/',
            method: 'get',
            responseType:'blob'
        })

    },
    chuyuandownload(){
        return $axios({
            url: 'chuyuan/download/',
            method: 'get',
            responseType:'blob'
        })

    },
    lowruyuandownload(){
        return $axios({
            url: 'lowruyuan/download/',
            method: 'get',
            responseType:'blob'
        })

    },
    lowzhuyuandownload(){
        return $axios({
            url: 'lowzhuyuan/download/',
            method: 'get',
            responseType:'blob'
        })

    },
    lowchuyuandownload(){
        return $axios({
            url: 'lowchuyuan/download/',
            method: 'get',
            responseType:'blob'
        })

    },
})
