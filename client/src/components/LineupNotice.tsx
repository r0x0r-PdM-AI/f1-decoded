type LineupNoticeProps = {
  nextSeason: number
  season: number
  what: string
}

// Between seasons, says the next season's lineup isn't confirmed yet and that
// the page shows last season's until the first race.
export default function LineupNotice({ nextSeason, season, what }: LineupNoticeProps) {
  return (
    <div className="mb-6 rounded-xl border border-carbon-700 bg-carbon-800 p-4">
      <p className="font-display text-lg text-silver-100">The {nextSeason} lineup is to be confirmed</p>
      <p className="mt-1 text-sm text-silver-400">
        It will appear here after the first race of {nextSeason}. Until then, these are the {what} from the{' '}
        {season} season.
      </p>
    </div>
  )
}
