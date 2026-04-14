export default $axios => ({
    find(params = {}) {
        return $axios({
            url: `/lowzhuyuan/`,
            method: 'get',
            params,
        })
    },
    findOne(id) {
        return $axios({
            url: `/lowzhuyuan/${id}/`,
            method: 'get',
        })
    },
    create(data) {
        return $axios({
            url: `/lowzhuyuan/`,
            method: 'post',
            data
        })
    },
    update(id, data) {
        return $axios({
            url: `/lowzhuyuan/${id}/`,
            method: 'put',
            data,
        })
    },
    delete(id) {
        return $axios({
            url: `/lowzhuyuan/${id}/`,
            method: 'delete',
        })
    }
})
