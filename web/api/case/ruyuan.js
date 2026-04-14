export default $axios => ({
    find(params = {}) {
        return $axios({
            url: `/ruyuan/`,
            method: 'get',
            params,
        })
    },
    findOne(id) {
        return $axios({
            url: `/ruyuan/${id}/`,
            method: 'get',
        })
    },
    create(data) {
        return $axios({
            url: `/ruyuan/`,
            method: 'post',
            data
        })
    },
    update(id, data) {
        return $axios({
            url: `/ruyuan/${id}/`,
            method: 'put',
            data,
        })
    },
    delete(id) {
        return $axios({
            url: `/ruyuan/${id}/`,
            method: 'delete',
        })
    }
})