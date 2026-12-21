import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchDrivers } from '../api/index'
import type { Driver } from '../api/index'
import PageHeader from '../components/PageHeader'
import DriverPhoto from '../components/DriverPhoto'
import LineupNotice from '../components/LineupNotice'

export default function Drivers() {
  const [drivers, setDrivers] = useState<Driver[]>([])
  const [season, setSeason] = useState<number | null>(null)
  const [nextSeason, setNextSeason] = useState<number | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchDrivers()
      .then((data) => {
        setDrivers(data.drivers)
        setSeason(data.season)
        setNextSeason(data.next_season)
      })
      .catch(() => setDrivers([]))
      .finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading drivers...</div>
  }

  if (drivers.length === 0) {
    return <div className="font-body text-silver-100">Failed to load drivers.</div>
  }

  const lineup = drivers.filter((driver) => driver.regular)
  const standIns = drivers.filter((driver) => !driver.regular)

  return (
    <div className="py-8 font-body text-silver-100">
      <PageHeader title="Drivers" subtitle={`${nextSeason ?? season} Formula 1 Driver Lineup`} />
      {nextSeason && season ? <LineupNotice nextSeason={nextSeason} season={season} what="drivers" /> : null}
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
        {lineup.map((driver) => (
          <Link
            key={driver.slug}
            to={`/drivers/${driver.slug}`}
            className="rounded-xl bg-carbon-800 flex flex-row items-center gap-4 p-4 transition-opacity hover:opacity-80"
            style={{ borderLeft: `4px solid ${driver.color}` }}
          >
            <div className="flex w-12 shrink-0 items-center">
              <span className="font-display text-3xl text-accent-amber">{driver.number}</span>
            </div>

            <div className="flex-1 min-w-0">
              <p className="font-display text-xl text-silver-100">{driver.name}</p>
              <p className="text-sm text-silver-400">{driver.team_name}</p>
              <p className="text-sm text-silver-400">{driver.nationality}</p>
            </div>

            <DriverPhoto
              driver={driver}
              className="h-16 w-14 shrink-0"
              imgClassName="object-cover object-top"
            />
          </Link>
        ))}
      </div>
      {standIns.length > 0 ? (
        <div className="mt-8">
          <h2 className="mb-3 font-display text-xl text-silver-100">Also raced in {season}</h2>
          <div className="flex flex-wrap gap-2">
            {standIns.map((driver) => (
              <Link
                key={driver.slug}
                to={`/drivers/${driver.slug}`}
                className="rounded-lg bg-carbon-800 px-3 py-2 text-sm text-silver-400 hover:text-silver-100"
                style={{ borderLeft: `3px solid ${driver.color}` }}
              >
                {driver.name} · {driver.team_name}
              </Link>
            ))}
          </div>
        </div>
      ) : null}
      <p className="mt-6 text-xs text-silver-600">
        Driver photos come from Wikimedia Commons under free licences. Each driver's page credits the photographer
        and licence.
      </p>
    </div>
  )
}
