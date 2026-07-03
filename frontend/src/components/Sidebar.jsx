import { useState, useEffect } from 'react'
import { companyApi, filingApi } from '../services/api'

function Sidebar({ selectedCompany, setSelectedCompany, selectedFiling, setSelectedFiling }) {
  const [companies, setCompanies] = useState([])
  const [filings, setFilings] = useState([])

  useEffect(() => {
    fetchCompanies()
  }, [])

  useEffect(() => {
    if (selectedCompany) {
      fetchFilings(selectedCompany.id)
    }
  }, [selectedCompany])

  const fetchCompanies = async () => {
    try {
      const response = await companyApi.getCompanies()
      setCompanies(response.data)
    } catch (error) {
      console.error('Error fetching companies:', error)
    }
  }

  const fetchFilings = async (companyId) => {
    try {
      const response = await filingApi.getFilings(companyId)
      setFilings(response.data)
    } catch (error) {
      console.error('Error fetching filings:', error)
    }
  }

  return (
    <div className="w-80 bg-white border-r border-gray-200 flex flex-col">
      <div className="p-6 border-b border-gray-200">
        <h1 className="text-2xl font-bold text-gray-900">FilingLens</h1>
        <p className="text-sm text-gray-500 mt-1">SEC Filing Analysis</p>
      </div>

      <div className="flex-1 overflow-y-auto p-4">
        <div className="mb-6">
          <h2 className="text-sm font-semibold text-gray-700 mb-3">Companies</h2>
          <div className="space-y-2">
            {companies.map((company) => (
              <button
                key={company.id}
                onClick={() => setSelectedCompany(company)}
                className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                  selectedCompany?.id === company.id
                    ? 'bg-primary text-white'
                    : 'hover:bg-gray-100 text-gray-700'
                }`}
              >
                <div className="font-medium">{company.ticker}</div>
                <div className="text-xs opacity-75 truncate">{company.name}</div>
              </button>
            ))}
          </div>
        </div>

        {selectedCompany && (
          <div>
            <h2 className="text-sm font-semibold text-gray-700 mb-3">Filings</h2>
            <div className="space-y-2">
              {filings.map((filing) => (
                <button
                  key={filing.id}
                  onClick={() => setSelectedFiling(filing)}
                  className={`w-full text-left px-3 py-2 rounded-lg text-sm transition-colors ${
                    selectedFiling?.id === filing.id
                      ? 'bg-primary text-white'
                      : 'hover:bg-gray-100 text-gray-700'
                  }`}
                >
                  <div className="font-medium">{filing.filing_type}</div>
                  <div className="text-xs opacity-75">{filing.filing_date}</div>
                </button>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default Sidebar
