import caseModule from "./case"


export default $axios => ({
    case: caseModule($axios)
})