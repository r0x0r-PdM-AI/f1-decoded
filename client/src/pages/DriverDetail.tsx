import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { fetchDriver } from '../api/index'
import type { DriverDetailResponse } from '../api/index'

export default function DriverDetail() {
  const { driverId } = useParams<{ driverId: string }>()
  const [data, setData] = useState<DriverDetailResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)

  useEffect(() => {
    if (!driverId) return
    fetchDriver(driverId)
      .then(setData)
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [driverId])

  if (loading) {
    return <div className="font-body text-silver-100">Loading driver...</div>
  }

  if (error || data === null) {
    return <div className="font-body text-silver-100">Failed to load driver.</div>
  }

  const { driver, race_results } = data

  return (
    <main className="bg-carbon-950 p-6 font-body text-silver-100 md:p-8">
      <Link to="/drivers" className="mb-6 inline-block text-silver-400 hover:text-silver-100">
        ← All Drivers
      </Link>

      <div
        className="mb-6 border-l-4 pl-4"
        style={{ borderLeftColor: driver.color }}
      >
        <h1 className="font-display text-4xl text-accent-amber">{driver.name}</h1>
        <p className="mt-1 text-silver-400">{driver.team_name}</p>
      </div>

      <section className="mb-6 rounded-xl bg-carbon-800 p-6">
        <h2 className="mb-4 font-display text-2xl text-silver-100">Driver Info</h2>
        <dl className="grid grid-cols-2 gap-3 sm:grid-cols-3">
          <div>
            <dt className="text-silver-400">Nationality</dt>
            <dd className="text-silver-100">{driver.nationality}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Number</dt>
            <dd className="font-display text-2xl text-accent-amber">#{driver.number}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Code</dt>
            <dd className="font-display text-xl text-silver-100">{driver.code}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Points</dt>
            <dd className="text-silver-100">{driver.points}</dd>
          </div>
          <div>
            <dt className="text-silver-400">Position</dt>
            <dd className="text-silver-100">{driver.position ?? '—'}</dd>
          </div>
        </dl>
      </section>

      <section>
        <h2 className="mb-4 font-display text-2xl text-silver-100">Race Results</h2>
        <div className="overflow-x-auto rounded-xl">
          <table className="w-full text-left text-sm">
            <thead className="bg-carbon-800 font-display text-silver-400">
              <tr>
                <th className="px-4 py-3">Round</th>
                <th className="px-4 py-3">Race</th>
                <th className="px-4 py-3">Grid</th>
                <th className="px-4 py-3">Position</th>
                <th className="px-4 py-3">Points</th>
              </tr>
            </thead>
            <tbody>
              {race_results.map((result, index) => (
                <tr
                  key={`${result.round}-${result.race_name}`}
                  className={index % 2 === 0 ? 'bg-carbon-900' : 'bg-carbon-800'}
                >
                  <td className="px-4 py-3 text-silver-400">{result.round}</td>
                  <td className="px-4 py-3 text-silver-100">{result.race_name}</td>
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
