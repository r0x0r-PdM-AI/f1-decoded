import { useEffect, useState, useRef } from 'react'
import { fetchDashboard } from '../api/index'
import type { DashboardResponse } from '../api/index'
import { formatDate } from '../utils/formatDate'

export default function Dashboard() {
  const [data, setData] = useState<DashboardResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const intervalRef = useRef<number | null>(null)
  const [countdown, setCountdown] = useState<string>('')
  // Count down to the next race, or between seasons to next season's opener.
  const upcomingRace = data?.next_race ?? data?.next_season?.opener ?? null
  const nextRaceDate = upcomingRace?.date
  const nextRaceTimeUtc = upcomingRace?.time_utc

  useEffect(() => {
    fetchDashboard().then(setData).finally(() => setLoading(false))
  }, [])

  useEffect(() => {
    if (!nextRaceTimeUtc || !nextRaceDate) return

    function updateCountdown() {
      const raceDateStr = nextRaceDate
      const raceTimeStr = (nextRaceTimeUtc ?? '00:00:00').replace('Z', '')
      const raceDate = new Date(`${raceDateStr}T${raceTimeStr}Z`)
      const now = new Date()
      const diff = raceDate.getTime() - now.getTime()

      if (diff <= 0) {
        setCountdown('Race in progress')
        return
      }

      const days = Math.floor(diff / (1000 * 60 * 60 * 24))
      const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60))
      const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60))
      const seconds = Math.floor((diff % (1000 * 60)) / 1000)
      setCountdown(`${days}d ${hours}h ${minutes}m ${seconds}s`)
    }

    updateCountdown()
    intervalRef.current = window.setInterval(updateCountdown, 1000)
    return () => {
      if (intervalRef.current !== null) {
        clearInterval(intervalRef.current)
      }
    }
  }, [nextRaceDate, nextRaceTimeUtc])

  if (loading) {
    return <div className="font-body text-silver-100">Loading dashboard...</div>
  }

  if (data === null) {
    return <div className="font-body text-silver-100">Failed to load dashboard.</div>
  }

  const season = data.next_race?.date?.slice(0, 4)
    ?? data.last_race?.season?.toString()
    ?? String(new Date().getFullYear())

  return (
    <div className="py-8 font-body text-silver-100">
      <section className="mb-24 w-full rounded-xl border-l-4 border-accent-amber bg-carbon-900 p-8">
        <p className="font-body text-xs uppercase tracking-widest text-accent-amber">
          {data.next_race ? 'Next Race' : data.next_season?.opener ? 'Season Opener' : data.next_season ? 'Next Season' : data.last_race ? 'Season Complete' : 'Next Race'}
        </p>
        {data.next_race ? (
          <>
            <p className="mt-1 font-display text-6xl uppercase text-accent-white">
              The {season} Season Is Here
            </p>
            <h1 className="mt-2 font-display text-5xl uppercase text-accent-white">
              {data.next_race.race_name}
            </h1>
            <p className="mt-1 font-body text-sm text-silver-400">
              Round {data.next_race.round} · {data.next_race.circuit_name} · {data.next_race.locality} · {data.next_race.country}
            </p>
            <p className="mt-3 font-body text-sm text-silver-400">
              {formatDate(data.next_race.date)}
            </p>
            {countdown && (
              <p className="mt-2 font-display text-3xl text-accent-amber">
                {countdown}
              </p>
            )}
          </>
        ) : data.next_season?.opener ? (
          <>
            <p className="mt-1 font-display text-6xl uppercase text-accent-white">
              The {data.next_season.season} Season Starts Soon
            </p>
            <h1 className="mt-2 font-display text-5xl uppercase text-accent-white">
              {data.next_season.opener.race_name}
            </h1>
            <p className="mt-1 font-body text-sm text-silver-400">
              Round {data.next_season.opener.round} · {data.next_season.opener.circuit_name} · {data.next_season.opener.locality} · {data.next_season.opener.country}
            </p>
            <p className="mt-3 font-body text-sm text-silver-400">
              {formatDate(data.next_season.opener.date)}
            </p>
            {countdown && (
              <p className="mt-2 font-display text-3xl text-accent-amber">
                {countdown}
              </p>
            )}
          </>
        ) : data.next_season ? (
          <>
            <p className="mt-1 font-display text-6xl uppercase text-accent-white">
              The {data.next_season.season} Season Is Coming
            </p>
            <p className="mt-3 font-body text-sm text-silver-400">
              Calendar to be announced
            </p>
          </>
        ) : data.last_race ? (
          <>
            <p className="mt-1 font-display text-6xl uppercase text-accent-white">
              The {data.last_race.season} Season Is Complete
            </p>
            {data.top3_drivers[0] && (
              <p className="mt-3 font-body text-sm text-silver-400">
                {data.last_race.season} Champion · {data.top3_drivers[0].name} · {data.top3_drivers[0].team_name}
              </p>
            )}
          </>
        ) : (
          <p className="mt-4 font-display text-2xl text-accent-amber">Season Complete</p>
        )}
      </section>

      <section className="mb-24">
        {data.last_race ? (
          <>
            <h2 className="font-display text-3xl uppercase text-accent-white">
              {data.last_race.race_name}
            </h2>
            <p className="mb-4 font-body text-xs uppercase tracking-widest text-silver-400">
              Round {data.last_race.round}
            </p>
            <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
              {data.last_race.podium.map((entry) => (
                <div
                  key={`${entry.position}-${entry.driver_name}`}
                  className="rounded-xl bg-carbon-900 p-4"
                  style={{ borderLeft: `4px solid ${entry.team_color}` }}
                >
                  <div className="flex items-start justify-between">
                    <p className="font-display text-2xl text-accent-amber">P{entry.position}</p>
                    <p className="font-body text-sm text-silver-400">{entry.points} pts</p>
                  </div>
                  <p className="mt-2 font-display text-lg uppercase text-accent-white">
                    {entry.driver_name}
                  </p>
                  <p className="text-sm text-silver-400">{entry.team_name}</p>
                </div>
              ))}
              <div
                className="rounded-xl bg-carbon-900 p-4"
                style={{ borderLeft: `4px solid ${data.last_race.fastest_lap.team_color}` }}
              >
                <p className="font-body text-xs uppercase tracking-widest text-accent-amber">
                  ⚡ Fastest Lap
                </p>
                <p className="mt-2 font-display text-lg uppercase text-accent-white">
                  {data.last_race.fastest_lap.driver_name}
                </p>
                <p className="text-sm text-silver-400">{data.last_race.fastest_lap.team_name}</p>
                <p className="mt-1 font-display text-lg text-silver-100">
                  {data.last_race.fastest_lap.lap_time}
                </p>
              </div>
            </div>
          </>
        ) : (
          <p className="text-silver-400">No results yet</p>
        )}
      </section>

      <section className="mb-24">
        <div className="grid gap-6 md:grid-cols-2">
          <div>
            <p className="mb-3 font-body text-xs uppercase tracking-widest text-silver-400">
              Drivers Championship
            </p>
            <div className="space-y-2">
              {data.top3_drivers.map((driver, index) => (
                <div
                  key={driver.slug}
                  className={`flex items-center rounded-xl bg-carbon-900 px-4 py-3 border-l-4 ${
                    index === 0 ? 'border-accent-amber' : 'border-transparent'
                  }`}
                >
                  <p className="w-8 font-display text-xl text-silver-600">
                    {driver.position ?? index + 1}
                  </p>
                  <div className="flex-1">
                    <p className="font-display text-lg uppercase text-accent-white">{driver.name}</p>
                    <p className="text-sm text-silver-400">{driver.team_name}</p>
                  </div>
                  <p className="font-display text-lg text-accent-amber">{driver.points} pts</p>
                </div>
              ))}
            </div>
          </div>

          <div>
            <p className="mb-3 font-body text-xs uppercase tracking-widest text-silver-400">
              Constructors Championship
            </p>
            <div className="space-y-2">
              {data.top3_teams.map((team, index) => (
                <div
                  key={team.slug}
                  className={`flex items-center rounded-xl bg-carbon-900 px-4 py-3 border-l-4 ${
                    index === 0 ? 'border-accent-amber' : 'border-transparent'
                  }`}
                >
                  <p className="w-8 font-display text-xl text-silver-600">
                    {team.standing_position ?? index + 1}
                  </p>
                  <div className="flex-1">
                    <p className="font-display text-lg uppercase text-accent-white">{team.name}</p>
                    <p className="text-sm text-silver-400">{team.nationality}</p>
                  </div>
                  <p className="font-display text-lg text-accent-amber">{team.points} pts</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      <section>
        <div className="mb-4 flex items-center justify-between">
          <p className="font-body text-xs uppercase tracking-widest text-silver-400">
            Latest News
          </p>
        </div>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {data.news.slice(0, 4).map((item) => (
            <a
              href={item.link}
              target="_blank"
              rel="noopener noreferrer"
              key={item.headline}
            >
              <article className="rounded-xl bg-carbon-900 p-4 transition-opacity hover:opacity-80">
                <p className="mb-2 font-body text-xs uppercase tracking-widest text-accent-amber">
                  {item.category}
                </p>
                <p className="font-display text-lg uppercase text-accent-white">{item.headline}</p>
              </article>
            </a>
          ))}
        </div>
      </section>
    </div>
  )
}
