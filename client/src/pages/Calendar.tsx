import { useEffect, useState } from 'react'
import { fetchCalendar } from '../api/index'
import type { CalendarResponse, Race } from '../api/index'
import PageHeader from '../components/PageHeader'
import { formatDate } from '../utils/formatDate'

export default function Calendar() {
  const [data, setData] = useState<CalendarResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)
  const [timeMode, setTimeMode] = useState<'track' | 'local'>('track')

  function formatRaceTime(race: Race): string {
    if (!race.time_utc || !race.date) return 'TBC'
    const timeClean = race.time_utc.replace('Z', '')
    const dt = new Date(`${race.date}T${timeClean}Z`)
    const tz = timeMode === 'track' && race.timezone ? race.timezone : undefined
    return new Intl.DateTimeFormat('en-GB', {
      hour: '2-digit',
      minute: '2-digit',
      timeZoneName: 'shortOffset',
      ...(tz ? { timeZone: tz } : {}),
    }).format(dt)
  }

  useEffect(() => {
    fetchCalendar()
      .then(setData)
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading calendar...</div>
  }

  if (error || data === null) {
    return <div className="font-body text-silver-100">Failed to load calendar.</div>
  }

  const season = data.races[0]?.date?.slice(0, 4) ?? String(new Date().getFullYear())

  return (
    <div className="py-8 font-body text-silver-100">
      {/* Page header */}
      <div className="mb-8 flex items-end justify-between">
        <PageHeader
          title="Calendar"
          subtitle={`${season} Season — ${data.races.length} Rounds`}
        />
        {/* Track Time / My Time toggle */}
        <div className="flex shrink-0 items-center gap-2 self-start">
          <button
            onClick={() => setTimeMode('track')}
            className={`px-3 py-1 font-body text-xs uppercase tracking-widest transition-colors ${
              timeMode === 'track'
                ? 'bg-accent-amber text-carbon-950'
                : 'border border-silver-600 text-silver-400 hover:text-silver-100'
            }`}
          >
            Track Time
          </button>
          <button
            onClick={() => setTimeMode('local')}
            className={`px-3 py-1 font-body text-xs uppercase tracking-widest transition-colors ${
              timeMode === 'local'
                ? 'bg-accent-amber text-carbon-950'
                : 'border border-silver-600 text-silver-400 hover:text-silver-100'
            }`}
          >
            My Time
          </button>
        </div>
      </div>

      {/* Race rows */}
      <div className="space-y-2">
        {data.races.map((race) => {
          const isNext = race.status === 'next'
          const isPast = race.status === 'past'

          return (
            <div
              key={race.round}
              className={`flex items-center gap-4 rounded-xl border-l-4 px-4 py-4 ${
                isNext ? 'bg-carbon-800' : 'bg-carbon-900'
              } ${isNext ? 'border-accent-amber' : 'border-transparent'}`}
            >
              {/* Round number */}
              <div className="w-10 shrink-0 text-center">
                <span className={`font-display text-2xl ${
                  isNext ? 'text-accent-amber' : 'text-silver-600'
                }`}>
                  {String(race.round).padStart(2, '0')}
                </span>
              </div>

              {/* Race info */}
              <div className="flex-1 min-w-0">
                <p className={`font-display text-xl uppercase ${
                  isPast ? 'text-silver-600' : 'text-accent-white'
                }`}>
                  {race.race_name}
                </p>
                <p className="text-sm text-silver-400">
                  {race.circuit_name} · {race.country}
                </p>
              </div>

              {/* Date and time */}
              <div className="shrink-0 text-right">
                <p className={`font-body text-sm ${
                  isPast ? 'text-silver-600' : 'text-silver-400'
                }`}>
                  {formatDate(race.date)}
                </p>
                <p className={`font-body text-sm ${
                  isPast ? 'text-silver-600' : 'text-silver-400'
                }`}>
                  {formatRaceTime(race)}
                </p>
              </div>

              {/* Status badge */}
              <div className="w-24 shrink-0 text-right">
                {race.status === 'next' && (
                  <span className="border border-accent-amber px-2 py-1 font-body text-xs uppercase tracking-widest text-accent-amber">
                    Next Race
                  </span>
                )}
                {race.status === 'previous' && (
                  <span className="font-body text-xs uppercase tracking-widest text-silver-400">
                    Previous
                  </span>
                )}
                {race.status === 'past' && (
                  <span className="font-body text-xs uppercase tracking-widest text-silver-600">
                    Past
                  </span>
                )}
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
