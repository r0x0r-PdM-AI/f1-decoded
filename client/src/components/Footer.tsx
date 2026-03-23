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
        <div className="flex flex-col gap-4">
          <p className="font-display text-xl uppercase text-accent-white">F1 Decoded</p>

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

          <p className="text-xs text-silver-600">Data provided by Jolpica F1 API</p>
        </div>
      </div>
    </footer>
  )
}