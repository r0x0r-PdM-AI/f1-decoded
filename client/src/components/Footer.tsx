import { Link } from 'react-router-dom'

const footerLinks = [
  { label: 'Dashboard', to: '/' },
  { label: 'Drivers', to: '/drivers' },
  { label: 'Teams', to: '/teams' },
  { label: 'Standings', to: '/standings' },
  { label: 'Calendar', to: '/calendar' },
]

export default function Footer() {
  return (
    <footer className="mt-auto w-full bg-carbon-900">
      <div className="mx-auto max-w-7xl px-6 py-8 lg:px-8">
        <div className="flex flex-col gap-6 sm:flex-row sm:items-start sm:justify-between">
          <div className="flex flex-col gap-1">
            <p className="font-display text-xl uppercase text-accent-white">F1 Decoded</p>
            <p className="text-xs text-silver-600">© {new Date().getFullYear()} F1 Decoded. Fan Project - not affiliated with F1</p>
            <p className="text-xs text-silver-600">Data provided by Jolpica F1 API</p>
          </div>
          <nav className="flex flex-wrap gap-4">
            {footerLinks.map((link) => (
              <Link
                key={link.to}
                to={link.to}
                className="text-sm text-silver-400 transition-colors hover:text-silver-100"
              >
                {link.label}
              </Link>
            ))}
          </nav>
        </div>
      </div>
    </footer>
  )
}