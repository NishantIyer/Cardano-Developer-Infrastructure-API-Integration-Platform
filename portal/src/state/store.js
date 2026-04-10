export const initialPortalState = {
  selectedSection: 'overview',
  selectedApiCollection: 'Blockchain Data',
  lastRequestStatus: null,
}

export function portalReducer(state, action) {
  switch (action.type) {
    case 'set-section':
      return { ...state, selectedSection: action.value }
    case 'set-collection':
      return { ...state, selectedApiCollection: action.value }
    case 'set-request-status':
      return { ...state, lastRequestStatus: action.value }
    default:
      return state
  }
}
