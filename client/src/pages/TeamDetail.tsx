import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { fetchTeam } from '../api/index'
import type { TeamDetailResponse } from '../api/index'

export default function TeamDetail() {
  const { teamId } = useParams<{ teamId: string }>()
  const [data, setData] = useState<TeamDetailResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)

  useEffect(() => {
    if (!teamId) return
    fetchTeam(teamId)
      .then(setData)
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [teamId])

  if (loading) {
    return <div className="font-body text-silver-100">Loading team...</div>
  }

  if (error || data === null) {
    return <div className="font-body text-silver-100">Failed to load team.</div>
  }

  const { team, drivers, race_results } = data

  return (
    <main className="bg-carbon-950 p-6 font-body text-silver-100 md:p-8">
      <Link to="/teams" className="mb-6 inline-block text-silver-400 hover:text-silver-100">
        ← All Teams
      </Link>

      <div
        className="mb-6 border-l-4 pl-4"
        style={{ borderLeftColor: team.color }}
      >
        <h1 className="font-display text-4xl text-accent-amber">{team.name}</h1>
      </div>

      <section className="mb-6 rounded-xl bg-carbon-800 p-6">
        <h2 className="mb-4 font-display text-2xl text-silver-100">Team Info</h2>
        <dl className="grid grid-cols-2 gap-3 sm:grid-cols-3">
          <div>
            <dt className="text-silver-400">Nationality</dt>
            <dd className="text-silver-100">{team.nationality}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Car</dt>
            <dd className="text-silver-100">{team.car_name}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Principal</dt>
            <dd className="text-silver-100">{team.principal}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Points</dt>
            <dd className="text-silver-100">{team.points}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Position</dt>
            <dd className="text-silver-100">{team.standing_position ?? '—'}</dd>
          </div>
        </dl>
      </section>

      <section className="mb-6">
        <h2 className="mb-4 font-display text-2xl text-silver-100">Drivers</h2>
        <div className="grid grid-cols-2 gap-4 sm:grid-cols-3">
          {drivers.map((driver) => (
            <Link
              key={driver.slug}
              to={`/drivers/${driver.slug}`}
              className="rounded-xl bg-carbon-800 p-4 transition-opacity hover:opacity-80"
            >
              <p className="font-display text-2xl text-accent-amber">#{driver.number}</p>
              <p className="mt-1 font-display text-lg text-silver-100">{driver.name}</p>
              <p className="text-silver-400">{driver.nationality}</p>
            </Link>
          ))}
        </div>
      </section>

      <section>
        <h2 className="mb-4 font-display text-2xl text-silver-100">Race Results</h2>
        <div className="overflow-x-auto rounded-xl">
          <table className="w-full text-left text-sm">
            <thead className="bg-carbon-800 font-display text-silver-400">
              <tr>
                <th className="px-4 py-3">Round</th>
                <th className="px-4 py-3">Race</th>
                <th className="px-4 py-3">Driver</th>
                <th className="px-4 py-3">Grid</th>
                <th className="px-4 py-3">Position</th>
                <th className="px-4 py-3">Points</th>
              </tr>
            </thead>
            <tbody>
              {race_results.map((result, index) => (
                <tr
                  key={`${result.round}-${result.driver_name}`}
                  className={index % 2 === 0 ? 'bg-carbon-900' : 'bg-carbon-800'}
                >
                  <td className="px-4 py-3 text-silver-400">{result.round}</td>
                  <td className="px-4 py-3 text-silver-100">{result.race_name}</td>
                  <td className="px-4 py-3 text-silver-100">{result.driver_name}</td>
                  <td className="px-4 py-3 text-silver-400">{result.grid}</td>
                  <td className="px-4 py-3 font-display text-accent-amber">{result.position_display}</td>
                  <td className="px-4 py-3 text-silver-100">{result.points}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  )
}
