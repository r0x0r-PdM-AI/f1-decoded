import { useEffect, useState } from 'react'
import { fetchCalendar } from '../api/index'
import type { CalendarResponse, Race } from '../api/index'

type Status = Race['status']

const statusTextClass: Record<string, string> = {
  past: 'text-silver-600',
  previous: 'text-silver-400',
  next: 'text-accent-amber',
  upcoming: 'text-silver-100',
}

const statusBadge: Record<string, string> = {
  past: 'Past',
  previous: 'Last Race',
  next: 'Next Race',
  upcoming: '',
}

export default function Calendar() {
  const [data, setData] = useState<CalendarResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(false)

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

  return (
    <main className="bg-carbon-950 p-6 font-body text-silver-100 md:p-8">
      <h1 className="mb-6 font-display text-4xl text-accent-amber">Calendar</h1>

      <div className="overflow-x-auto rounded-xl">
        <table className="w-full text-left text-sm">
          <thead className="bg-carbon-800 font-display text-silver-400">
            <tr>
              <th className="px-4 py-3">Round</th>
              <th className="px-4 py-3">Race</th>
              <th className="px-4 py-3">Circuit</th>
              <th className="px-4 py-3">Country</th>
              <th className="px-4 py-3">Date</th>
              <th className="px-4 py-3">Time (UTC)</th>
              <th className="px-4 py-3">Status</th>
            </tr>
          </thead>
          <tbody>
            {data.races.map((race) => {
              const isNext = race.status === 'next'
              const isPrevious = race.status === 'previous'
              return (
                <tr
                  key={race.round}
                  className={
                    isNext
                      ? 'bg-carbon-700'
                      : isPrevious
                        ? 'bg-carbon-800'
                        : 'bg-carbon-900'
                  }
                  style={isNext ? { borderLeft: '4px solid #f97316' } : undefined}
                >
                  <td className={`px-4 py-3 font-display ${statusTextClass[race.status] ?? 'text-silver-100'}`}>
                    {race.round}
                  </td>
                  <td className={`px-4 py-3 ${statusTextClass[race.status] ?? 'text-silver-100'}`}>
                    {race.name}
                  </td>
                  <td className="px-4 py-3 text-silver-400">{race.circuit}</td>
                  <td className="px-4 py-3 text-silver-400">{race.country}</td>
                  <td className="px-4 py-3 text-silver-400">{race.date}</td>
                  <td className="px-4 py-3 text-silver-400">
                    {race.time_utc ?? 'TBC'}
                  </td>
                  <td className="px-4 py-3">
                    {statusBadge[race.status] && (
                      <span className={`font-display text-xs ${statusTextClass[race.status] ?? ''}`}>
                        {statusBadge[race.status]}
                      </span>
                    )}
                  </td>
                </tr>
              )
            })}
          </tbody>
        </table>
      </div>
    </main>
  )
}
