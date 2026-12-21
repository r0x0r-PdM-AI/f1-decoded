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
  const lineup = drivers.filter((driver) => driver.regular)
  const standIns = drivers.filter((driver) => !driver.regular)

  return (
    <div className="py-8 font-body text-silver-100">
      <Link to="/teams" className="mb-6 inline-block text-silver-400 hover:text-silver-100">
        ← All Teams
      </Link>

      <div
        className="mb-6 border-l-4 pl-4"
        style={{ borderLeftColor: team.color }}
      >
        <h1 className="font-display text-5xl text-accent-white">{team.name}</h1>
      </div>

      <section className="mb-6">
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Points</p>
            <p className="font-display text-3xl text-silver-100">{team.points}</p>
          </div>
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Wins</p>
            <p className="font-display text-3xl text-silver-100">{team.wins}</p>
          </div>
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Nationality</p>
            <p className="font-display text-3xl text-silver-100">{team.nationality}</p>
          </div>
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Principal</p>
            <p className="font-display text-3xl text-silver-100">{team.principal}</p>
          </div>
        </div>

        <div className="mt-3 grid grid-cols-1 gap-3 sm:grid-cols-2">
          {lineup.map((driver) => (
            <Link
              key={driver.slug}
              to={`/drivers/${driver.slug}`}
              className="flex items-center gap-4 rounded-xl bg-carbon-800 p-4 transition-opacity hover:opacity-80"
              style={{ borderLeft: `4px solid ${team.color}` }}
            >
              <span className="font-display text-3xl text-accent-white">#{driver.number}</span>
              <div>
                <p className="font-display text-xl text-silver-100">{driver.name}</p>
                <p className="text-sm text-silver-400">{driver.nationality}</p>
              </div>
            </Link>
          ))}
        </div>
        {standIns.length > 0 ? (
          <p className="mt-3 text-sm text-silver-400">
            Also raced:{' '}
            {standIns.map((driver, index) => (
              <span key={driver.slug}>
                {index > 0 ? ', ' : null}
                <Link to={`/drivers/${driver.slug}`} className="underline decoration-silver-600 hover:text-silver-100">
                  {driver.name}
                </Link>
              </span>
            ))}
          </p>
        ) : null}
      </section>

      <section>
        <h2 className="mb-4 font-display text-2xl text-silver-100">Race Results</h2>
        <div className="overflow-x-auto rounded-xl">
          <table className="w-full text-left text-sm">
            <thead className="bg-carbon-800 font-display text-xs uppercase tracking-widest text-silver-400">
              <tr>
                <th className="px-4 py-3">Round</th>
                <th className="px-4 py-3">Race</th>
                <th className="px-4 py-3">Driver</th>
                <th className="px-4 py-3">Grid</th>
                <th className="px-4 py-3">Finish</th>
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
                  <td
                    className={
                      result.position_display === '1'
                        ? 'px-4 py-3 font-display text-blue-400'
                        : result.position_display === '2' || result.position_display === '3'
                          ? 'px-4 py-3 font-display text-accent-bronze'
                          : 'px-4 py-3 font-display text-silver-400'
                    }
                  >
                    {result.position_display}
                  </td>
                  <td className="px-4 py-3 text-silver-100">{result.points}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  )
}
