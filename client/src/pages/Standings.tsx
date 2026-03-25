import { useEffect, useState } from 'react'
import { fetchStandings } from '../api/index'
import type { StandingsResponse } from '../api/index'
import PageHeader from '../components/PageHeader'

type Tab = 'drivers' | 'constructors'

export default function Standings() {
  const [data, setData] = useState<StandingsResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)
  const [activeTab, setActiveTab] = useState<Tab>('drivers')

  useEffect(() => {
    fetchStandings()
      .then(setData)
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading standings...</div>
  }

  if (error || data === null) {
    return <div className="font-body text-silver-100">Failed to load standings.</div>
  }

  const season = String(new Date().getFullYear())

  return (
    <div className="py-8 font-body text-silver-100">
      <PageHeader title="Standings" subtitle={`${season} Season — Championship Tables`} />

      <div className="mb-6 flex gap-6 border-b border-carbon-700">
        <button
          onClick={() => setActiveTab('drivers')}
          className={`pb-3 font-display text-xl transition-colors ${
            activeTab === 'drivers'
              ? 'border-b-2 border-accent-amber text-accent-amber'
              : 'text-silver-400 hover:text-silver-100'
          }`}
        >
          Drivers
        </button>
        <button
          onClick={() => setActiveTab('constructors')}
          className={`pb-3 font-display text-xl transition-colors ${
            activeTab === 'constructors'
              ? 'border-b-2 border-accent-amber text-accent-amber'
              : 'text-silver-400 hover:text-silver-100'
          }`}
        >
          Constructors
        </button>
      </div>

      {activeTab === 'drivers' && (
        <div className="overflow-x-auto rounded-xl">
          <table className="w-full text-left text-sm">
            <thead className="bg-carbon-800 font-display text-xs uppercase tracking-widest text-silver-400">
              <tr>
                <th className="px-4 py-3">Position</th>
                <th className="px-4 py-3">Driver</th>
                <th className="px-4 py-3">Team</th>
                <th className="px-4 py-3">Points</th>
                <th className="px-4 py-3">Wins</th>
              </tr>
            </thead>
            <tbody>
              {data.driver_standings.map((driver, index) => (
                <tr
                  key={driver.slug}
                  className={index % 2 === 0 ? 'bg-carbon-900' : 'bg-carbon-800'}
                >
                  <td
                    className={`px-4 py-3 font-display text-silver-400 border-l-[3px] ${
                      index === 0 ? 'border-accent-amber' : 'border-transparent'
                    }`}
                  >
                    {driver.position ?? index + 1}
                  </td>
                  <td className="px-4 py-3 text-silver-100">{driver.name}</td>
                  <td className="px-4 py-3 text-silver-400">{driver.team_name}</td>
                  <td className="px-4 py-3 text-accent-amber">{driver.points}</td>
                  <td className="px-4 py-3 text-silver-400">{driver.wins}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {activeTab === 'constructors' && (
        <div className="overflow-x-auto rounded-xl">
          <table className="w-full text-left text-sm">
            <thead className="bg-carbon-800 font-display text-xs uppercase tracking-widest text-silver-400">
              <tr>
                <th className="px-4 py-3">Position</th>
                <th className="px-4 py-3">Team</th>
                <th className="px-4 py-3">Points</th>
                <th className="px-4 py-3">Wins</th>
              </tr>
            </thead>
            <tbody>
              {data.constructor_standings.map((team, index) => (
                <tr
                  key={team.slug}
                  className={index % 2 === 0 ? 'bg-carbon-900' : 'bg-carbon-800'}
                >
                  <td
                    className={`px-4 py-3 font-display text-silver-400 border-l-[3px] ${
                      index === 0 ? 'border-accent-amber' : 'border-transparent'
                    }`}
                  >
                    {team.standing_position ?? index + 1}
                  </td>
                  <td className="px-4 py-3 text-silver-100">{team.name}</td>
                  <td className="px-4 py-3 text-accent-amber">{team.points}</td>
                  <td className="px-4 py-3 text-silver-400">{team.wins}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}
