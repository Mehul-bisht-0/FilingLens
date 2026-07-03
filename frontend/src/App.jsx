import { useState } from 'react'
import './App.css'
import Chat from './components/Chat'
import Sidebar from './components/Sidebar'

function App() {
  const [selectedCompany, setSelectedCompany] = useState(null)
  const [selectedFiling, setSelectedFiling] = useState(null)

  return (
    <div className="flex h-screen bg-gray-50">
      <Sidebar
        selectedCompany={selectedCompany}
        setSelectedCompany={setSelectedCompany}
        selectedFiling={selectedFiling}
        setSelectedFiling={setSelectedFiling}
      />
      <main className="flex-1">
        <Chat selectedFiling={selectedFiling} />
      </main>
    </div>
  )
}

export default App
