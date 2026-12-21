export const BASE_URL = `${(import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000').replace(/\/$/, '')}/api`

// TypeScript Interfaces
export interface Driver {
  slug: string
  name: string
  first_name: string
  last_name: string
  code: string
  team_name: string
  team_slug: string
  color: string
  nationality: string
  number: number
  position: number | null
  points: number
  wins: number
  // Freely licensed photo from Wikimedia Commons, or null when none fits.
  photo_url: string | null
  photo_credit: string | null
  photo_license: string | null
  photo_license_url: string | null
  photo_source_url: string | null
  // False for a stand-in: in the standings, but not one of the team's two lineup drivers.
  regular: boolean
}

export interface TeamDriver {
  slug: string
  name: string
  first_name: string
  last_name: string
  code: string
  nationality: string
  number: number
  regular: boolean
}

export interface DriverRaceResult {
  round: number
  race_name: string
  grid: number
  points: number
  position_display: string
}

export interface TeamRaceResult {
  round: number
  race_name: string
  driver_name: string
  grid: number
  points: number
  position_display: string
}


export interface Team {
  id: number
  slug: string
  name: string
  color: string
  nationality: string
  car_name: string
  principal: string
  standing_position: number | null
  points: number
  wins: number
  drivers: TeamDriver[]
}

export interface Race {
  round: number
  race_name: string
  circuit_name: string
  locality: string
  country: string
  date: string
  time_utc: string | null
  timezone: string | null
  status: string
}

export interface NewsItem {
  headline: string
  category: string
  link: string
}

export interface PodiumEntry {
  driver_name: string
  finish_time: string
  points: number
  position: number
  team_color: string
  team_name: string
}

export interface FastestLap {
  driver_name: string
  lap_time: string
  team_color: string
  team_name: string
}

export interface LastRace {
  race_name: string
  round: number
  season: number
  podium: PodiumEntry[]
  fastest_lap: FastestLap
}

export interface NextSeason {
  season: number
  opener: Race | null
}

export interface DashboardResponse {
  top3_drivers: Driver[]
  top3_teams: Team[]
  next_race: Race | null
  next_season: NextSeason | null
  last_race: LastRace | null
  news: NewsItem[]
}


export interface StandingsResponse {
  driver_standings: Driver[]
  constructor_standings: Team[]
  // The season the site is showing, which stays on the finished season over the winter.
  season: number
}

// next_season is set from 14 days after the finale until the new season's first
// race, while that season's lineup isn't confirmed yet.
export interface DriversResponse {
  drivers: Driver[]
  season: number
  next_season: number | null
}

export interface TeamsResponse {
  teams: Team[]
  season: number
  next_season: number | null
}

export interface CalendarResponse {
  races: Race[]
}

export interface DriverDetailResponse {
  driver: Driver
  race_results: DriverRaceResult[]
}

export interface TeamDetailResponse {
  team: Team
  drivers: TeamDriver[]
  race_results: TeamRaceResult[]
}

// API Client Functions
export async function fetchDashboard(): Promise<DashboardResponse> {
  const response = await fetch(`${BASE_URL}/dashboard`)
  if (!response.ok) {
    throw new Error(`Failed to fetch dashboard: ${response.statusText}`)
  }
  return response.json()
}

export async function fetchDrivers(): Promise<DriversResponse> {
  const response = await fetch(`${BASE_URL}/drivers`)
  if (!response.ok) {
    throw new Error(`Failed to fetch drivers: ${response.statusText}`)
  }
  return response.json()
}

export async function fetchTeams(): Promise<TeamsResponse> {
  const response = await fetch(`${BASE_URL}/teams`)
  if (!response.ok) {
    throw new Error(`Failed to fetch teams: ${response.statusText}`)
  }
  return response.json()
}

export async function fetchStandings(): Promise<StandingsResponse> {
  const response = await fetch(`${BASE_URL}/standings`)
  if (!response.ok) {
    throw new Error(`Failed to fetch standings: ${response.statusText}`)
  }
  return response.json()
}

export async function fetchCalendar(): Promise<CalendarResponse> {
  const response = await fetch(`${BASE_URL}/calendar`)
  if (!response.ok) {
    throw new Error(`Failed to fetch calendar: ${response.statusText}`)
  }
  return response.json()
}

export async function fetchDriver(driverId: string): Promise<DriverDetailResponse> {
  const response = await fetch(`${BASE_URL}/drivers/${driverId}`)
  if (!response.ok) {
    throw new Error(`Failed to fetch driver: ${response.statusText}`)
  }
  return response.json()
}

export async function fetchTeam(teamId: string): Promise<TeamDetailResponse> {
  const response = await fetch(`${BASE_URL}/teams/${teamId}`)
  if (!response.ok) {
    throw new Error(`Failed to fetch team: ${response.statusText}`)
  }
  return response.json()
}
