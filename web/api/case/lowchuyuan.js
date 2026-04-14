export default $axios => ({
    find(params = {}) {
        return $axios({
            url: `/lowchuyuan/`,
            method: 'get',
            params,
        })
    },
    findOne(id, params = {}) {
        return $axios({
            url: `/lowchuyuan/${id}/`,
            method: 'get',
            params,
        })
    },
    create(data) {
        return $axios({
            url: `/lowchuyuan/`,
            method: 'post',
            data
        })
    },
    update(id, data) {
        return $axios({
            url: `/lowchuyuan/${id}/`,
            method: 'put',
            data,
        })
    },
    delete(id) {
        return $axios({
            url: `/lowchuyuan/${id}/`,
            method: 'delete',
        })
    }
})
