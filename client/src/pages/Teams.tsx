import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { fetchTeams } from '../api/index'
import type { Team } from '../api/index'

export default function Teams() {
  const [teams, setTeams] = useState<Team[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTeams().then(setTeams).finally(() => setLoading(false))
  }, [])

  if (loading) {
    return <div className="font-body text-silver-100">Loading teams...</div>
  }

  if (teams.length === 0) {
    return <div className="font-body text-silver-100">Failed to load teams.</div>
  }

  return (
    <main className="bg-carbon-950 p-6 font-body text-silver-100 md:p-8">
      <h1 className="mb-6 font-display text-4xl text-accent-amber">Teams</h1>
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-2">
        {teams.map((team) => (
          <Link
            key={team.slug}
            to={`/teams/${team.slug}`}
            className="rounded-xl bg-carbon-800 p-4 transition-opacity hover:opacity-80"
            style={{ borderLeft: `4px solid ${team.color}` }}
          >
            <p className="font-display text-2xl text-silver-100">{team.name}</p>
            <p className="mt-1 text-silver-400">{team.nationality}</p>
            <p className="text-silver-400">{team.car_name}</p>
            <p className="text-silver-400">{team.principal}</p>
            <p className="mt-2 font-display text-lg text-accent-amber">{team.points} pts</p>
          </Link>
        ))}
      </div>
    </main>
  )
}
