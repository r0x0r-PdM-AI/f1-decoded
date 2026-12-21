import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchTeams } from '../api/index'
import type { Team } from '../api/index'
import PageHeader from '../components/PageHeader'
import LineupNotice from '../components/LineupNotice'

export default function Teams() {
  const [teams, setTeams] = useState<Team[]>([])
  const [season, setSeason] = useState<number | null>(null)
  const [nextSeason, setNextSeason] = useState<number | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTeams()
      .then((data) => {
        setTeams(data.teams)
        setSeason(data.season)
        setNextSeason(data.next_season)
      })
      .catch(() => setTeams([]))
      .finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading teams...</div>
  }

  if (teams.length === 0) {
    return <div className="font-body text-silver-100">Failed to load teams.</div>
  }

  return (
    <div className="py-8 font-body text-silver-100">
      <PageHeader title="Teams" subtitle={`${nextSeason ?? season} Season — Constructor Lineup`} />
      {nextSeason && season ? <LineupNotice nextSeason={nextSeason} season={season} what="teams" /> : null}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        {teams.map((team) => (
          <Link
            key={team.slug}
            to={`/teams/${team.slug}`}
            className="rounded-xl bg-carbon-800 p-4 transition-opacity hover:opacity-80"
            style={{ borderLeft: `4px solid ${team.color}` }}
          >
            <p className="font-body text-xs uppercase tracking-widest text-silver-400">
              {team.nationality} · {team.car_name}
            </p>
            <p className="font-display text-3xl text-silver-100">{team.name}</p>
            <p className="mt-1 text-sm text-silver-400">Principal: {team.principal}</p>
          </Link>
        ))}
      </div>
    </div>
  )
}
