export default $axios => ({
    find(params = {}) {
        return $axios({
            url: `/zhuyuan/`,
            method: 'get',
            params,
        })
    },
    findOne(id) {
        return $axios({
            url: `/zhuyuan/${id}/`,
            method: 'get',
        })
    },
    create(data) {
        return $axios({
            url: `/zhuyuan/`,
            method: 'post',
            data
        })
    },
    update(id, data) {
        return $axios({
            url: `/zhuyuan/${id}/`,
            method: 'put',
            data,
        })
    },
    delete(id) {
        return $axios({
            url: `/zhuyuan/${id}/`,
            method: 'delete',
        })
    }
})