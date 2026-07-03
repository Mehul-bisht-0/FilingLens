import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

export const companyApi = {
  getCompanies: () => api.get('/companies'),
  getCompany: (id) => api.get(`/companies/${id}`),
}

export const filingApi = {
  getFilings: (companyId) => api.get(`/filings/${companyId}`),
  getFiling: (companyId, filingId) => api.get(`/filings/${companyId}/${filingId}`),
}

export const queryApi = {
  submitQuery: (data) => api.post('/query', data),
}

export const ingestApi = {
  ingestFiling: (ticker, filingType) => api.post('/ingest', null, { params: { ticker, filing_type: filingType } }),
}

export default api
