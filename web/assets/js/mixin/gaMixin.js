
let calGa = (week, day) => week * 7 + day

let calGaWeek = (ga) => Math.floor(ga / 7)

let calGaDay = (ga) => ga % 7

const gaMixin = {
    methods: {
        calGa,
        calGaWeek,
        calGaDay,

        gaToString: (ga) => {
            var ga_day = calGaDay(ga)
            return ga_day ? `${calGaWeek(ga)}周${ga_day}天` : `${calGaWeek(ga)}周`
        },
    }

}

export default gaMixin