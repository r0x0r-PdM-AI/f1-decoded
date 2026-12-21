import { useEffect, useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { fetchDriver } from '../api/index'
import type { DriverDetailResponse } from '../api/index'
import DriverPhoto, { PhotoCredit } from '../components/DriverPhoto'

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
    <div className="py-8 font-body text-silver-100">
      <Link to="/drivers" className="mb-6 inline-block text-silver-400 hover:text-silver-100">
        ← All Drivers
      </Link>

      <div className="mb-6 flex flex-col gap-4 sm:flex-row sm:items-end">
        <div className="w-40 shrink-0">
          <DriverPhoto driver={driver} className="h-48 w-40" imgClassName="object-contain" />
          <PhotoCredit driver={driver} />
        </div>
        <div
          className="border-l-4 pl-4"
          style={{ borderLeftColor: driver.color }}
        >
          <h1 className="font-display text-5xl text-accent-white">{driver.name}</h1>
          <p className="mt-1 font-body text-sm text-silver-400">
            #{driver.number} · {driver.nationality}
          </p>
        </div>
      </div>

      <section className="mb-6">
        <div className="grid grid-cols-1 gap-3 lg:grid-cols-4 sm:grid-cols-2 xs:grid-cols-1">
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Points</p>
            <p className="font-display text-3xl text-silver-100">{driver.points}</p>
          </div>
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Wins</p>
            <p className="font-display text-3xl text-silver-100">{driver.wins}</p>
          </div>
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Code</p>
            <p className="font-display text-3xl text-silver-100">{driver.code}</p>
          </div>
          <div className="rounded-xl bg-carbon-800 p-4 text-center">
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">Nationality</p>
            <p className="font-display text-3xl text-silver-100">{driver.nationality}</p>
          </div>
        </div>

        <div
          className="mt-3 rounded-xl bg-carbon-800 p-4"
          style={{ borderLeft: `4px solid ${driver.color}` }}
        >
          <p className="font-body text-xs uppercase tracking-widest text-silver-400">Constructor</p>
          <p className="font-display text-xl text-silver-100">{driver.team_name}</p>
        </div>
      </section>

      <section>
        <h2 className="mb-4 font-display text-2xl text-silver-100">Race Results</h2>
        <div className="overflow-x-auto rounded-xl">
          <table className="w-full text-left text-sm">
            <thead className="bg-carbon-800 font-display text-xs uppercase tracking-widest text-silver-400">
              <tr>
                <th className="px-4 py-3">Round</th>
                <th className="px-4 py-3">Race</th>
                <th className="px-4 py-3">Grid</th>
                <th className="px-4 py-3">Finish</th>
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
