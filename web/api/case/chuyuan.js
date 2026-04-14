export default $axios => ({
    find(params = {}) {
        return $axios({
            url: `/chuyuan/`,
            method: 'get',
            params,
        })
    },
    findOne(id, params = {}) {
        return $axios({
            url: `/chuyuan/${id}/`,
            method: 'get',
            params,
        })
    },
    create(data) {
        return $axios({
            url: `/chuyuan/`,
            method: 'post',
            data
        })
    },
    update(id, data) {
        return $axios({
            url: `/chuyuan/${id}/`,
            method: 'put',
            data,
        })
    },
    delete(id) {
        return $axios({
            url: `/chuyuan/${id}/`,
            method: 'delete',
        })
    }
})