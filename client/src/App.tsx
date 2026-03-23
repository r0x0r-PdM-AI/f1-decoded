import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Drivers from './pages/Drivers'
import Teams from './pages/Teams'
import Standings from './pages/Standings'
import Calendar from './pages/Calendar'
import DriverDetail from './pages/DriverDetail'
import TeamDetail from './pages/TeamDetail'
import Layout from './components/Layout'


function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/drivers" element={<Drivers />} />
          <Route path="/drivers/:driverId" element={<DriverDetail />} />
          <Route path="/teams" element={<Teams />} />
          <Route path="/teams/:teamId" element={<TeamDetail />} />
          <Route path="/standings" element={<Standings />} />
          <Route path="/calendar" element={<Calendar />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  )
}

export default App
