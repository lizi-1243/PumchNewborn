//极低早产接口
export default $axios => ({
    find(params = {}) {
        return $axios({
            url: `/lowruyuan/`,
            method: 'get',
            params,
        })
    },
    findOne(id) {
        return $axios({
            url: `/lowruyuan/${id}/`,
            method: 'get',
        })
    },
    create(data) {
        return $axios({
            url: `/lowruyuan/`,
            method: 'post',
            data
        })
    },
    update(id, data) {
        return $axios({
            url: `/lowruyuan/${id}/`,
            method: 'put',
            data,
        })
    },
    delete(id) {
        return $axios({
            url: `/lowruyuan/${id}/`,
            method: 'delete',
        })
    }
})
