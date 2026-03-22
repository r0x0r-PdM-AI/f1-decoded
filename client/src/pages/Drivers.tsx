import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchDrivers } from '../api/index'
import type { Driver } from '../api/index'

export default function Drivers() {
  const [drivers, setDrivers] = useState<Driver[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchDrivers().then(setDrivers).finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading drivers...</div>
  }

  if (drivers.length === 0) {
    return <div className="font-body text-silver-100">Failed to load drivers.</div>
  }

  return (
    <main className="bg-carbon-950 p-6 font-body text-silver-100 md:p-8">
      <h1 className="mb-6 font-display text-4xl text-accent-amber">Drivers</h1>
      <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
        {drivers.map((driver) => (
          <Link
            key={driver.slug}
            to={`/drivers/${driver.slug}`}
            className="rounded-xl bg-carbon-800 p-4 transition-opacity hover:opacity-80"
            style={{ borderLeft: `4px solid ${driver.color}` }}
          >
            <p className="font-display text-3xl text-accent-amber">{driver.number}</p>
            <p className="mt-1 font-display text-xl text-silver-100">{driver.name}</p>
            <p className="text-silver-400">{driver.team_name}</p>
            <p className="text-silver-400">{driver.nationality}</p>
          </Link>
        ))}
      </div>
    </main>
  )
}
