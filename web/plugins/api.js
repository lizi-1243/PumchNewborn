import apiModule from '~/api'

export default function ({ $axios }, inject) {
    const api = apiModule($axios)

    inject('api', api)
}