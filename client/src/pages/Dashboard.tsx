import { useEffect, useState } from 'react'
import { fetchDashboard } from '../api/index'
import type { DashboardResponse } from '../api/index'

export default function Dashboard() {
  const [data, setData] = useState<DashboardResponse | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchDashboard().then(setData).finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading dashboard...</div>
  }

  if (data === null) {
    return <div className="font-body text-silver-100">Failed to load dashboard.</div>
  }

  return (
    <main className="space-y-6 bg-carbon-950 p-6 text-silver-100 font-body md:p-8">
      <section className="w-full rounded-xl bg-carbon-900 p-6">
        <h1 className="font-display text-4xl text-accent-amber md:text-5xl">F1 Decoded Dashboard</h1>
        {data.next_race ? (
          <div className="mt-4 space-y-1">
            <p className="font-display text-3xl">{data.next_race.name}</p>
            <p className="text-silver-200">{data.next_race.circuit}</p>
            <p className="text-silver-400">{data.next_race.country}</p>
            <p className="text-accent-amber">{data.next_race.date}</p>
          </div>
        ) : (
          <p className="mt-4 font-display text-2xl text-accent-amber">Season Complete</p>
        )}
      </section>

      <section className="rounded-xl bg-carbon-800 p-6">
        <h2 className="font-display text-3xl text-accent-amber">Last Race</h2>
        {data.last_race ? (
          <div className="mt-4 space-y-5">
            <p className="font-display text-2xl text-silver-100">{data.last_race.race_name}</p>

            <div className="space-y-2">
              <h3 className="font-display text-xl text-silver-200">Podium</h3>
              {data.last_race.podium.map((entry) => (
                <div
                  key={`${entry.position}-${entry.driver_name}`}
                  className="rounded-md border border-carbon-700 bg-carbon-900 p-3"
                  style={{ borderLeft: `4px solid ${entry.team_color}` }}
                >
                  <p className="font-display text-lg text-accent-amber">P{entry.position}</p>
                  <p className="text-silver-100">{entry.driver_name}</p>
                  <p className="text-silver-400">{entry.team_name}</p>
                  <p className="text-silver-200">{entry.points} pts</p>
                </div>
              ))}
            </div>

            <div className="rounded-md border border-carbon-700 bg-carbon-900 p-4">
              <h3 className="font-display text-xl text-silver-200">Fastest Lap</h3>
              <p className="mt-2 text-silver-100">{data.last_race.fastest_lap.driver_name}</p>
              <p className="text-accent-amber">{data.last_race.fastest_lap.lap_time}</p>
              <p className="text-silver-400">{data.last_race.fastest_lap.team_name}</p>
            </div>
          </div>
        ) : (
          <p className="mt-4 text-silver-300">No results yet</p>
        )}
      </section>

      <section className="rounded-xl bg-carbon-900 p-6">
        <h2 className="font-display text-3xl text-accent-amber">Championship Snapshot</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-2">
          <div className="rounded-md border border-carbon-700 bg-carbon-800 p-4">
            <h3 className="font-display text-2xl text-silver-100">Drivers</h3>
            <div className="mt-3 space-y-2">
              {data.top3_drivers.map((driver, index) => (
                <div key={driver.slug} className="rounded bg-carbon-900 p-3">
                  <p className="font-display text-lg text-accent-amber">P{driver.position ?? index + 1}</p>
                  <p className="text-silver-100">{driver.name}</p>
                  <p className="text-silver-400">{driver.team_name}</p>
                  <p className="text-silver-200">{driver.points} pts</p>
                </div>
              ))}
            </div>
          </div>

          <div className="rounded-md border border-carbon-700 bg-carbon-800 p-4">
            <h3 className="font-display text-2xl text-silver-100">Constructors</h3>
            <div className="mt-3 space-y-2">
              {data.top3_teams.map((team, index) => (
                <div key={team.slug} className="rounded bg-carbon-900 p-3">
                  <p className="font-display text-lg text-accent-amber">P{team.standing_position ?? index + 1}</p>
                  <p className="text-silver-100">{team.name}</p>
                  <p className="text-silver-400">{team.nationality}</p>
                  <p className="text-silver-200">{team.points} pts</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </section>

      <section>
        <h2 className="font-display text-3xl text-accent-amber">News</h2>
        <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {data.news.slice(0, 4).map((item) => (
            <article key={item.headline} className="rounded-xl bg-carbon-800 p-4">
              <p className="font-display text-xl text-silver-100">{item.headline}</p>
              <p className="mt-2 text-silver-400">{item.category}</p>
            </article>
          ))}
        </div>
      </section>
    </main>
  )
}
