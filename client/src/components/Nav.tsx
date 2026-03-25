import { useState } from 'react'
import { Link, useLocation } from 'react-router-dom'

const navLinks = [
	{ label: 'Dashboard', to: '/' },
	{ label: 'Drivers', to: '/drivers' },
	{ label: 'Teams', to: '/teams' },
	{ label: 'Standings', to: '/standings' },
	{ label: 'Calendar', to: '/calendar' },
]

function isActivePath(pathname: string, to: string) {
	if (to === '/') {
		return pathname === '/'
	}

	return pathname.startsWith(to)
}

export default function Nav() {
	const { pathname } = useLocation()
	const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false)

	return (
		<header className="sticky top-0 z-50 w-full bg-carbon-800">
			<div className="mx-auto max-w-7xl px-6 lg:px-8">
				<div className="flex items-center justify-between py-4">
					<Link
						to="/"
						className="font-display text-3xl uppercase tracking-wide text-accent-white"
					>
						F1 Decoded
					</Link>

					<nav className="hidden items-center gap-6 md:flex">
						{navLinks.map((link) => {
							const isActive = isActivePath(pathname, link.to)

							return (
								<Link
									key={link.to}
									to={link.to}
									className={[
										'font-body text-sm uppercase tracking-widest',
										isActive
											? 'border-b-2 border-accent-amber pb-1 text-accent-white'
											: 'text-silver-400 transition-colors hover:text-silver-100',
									].join(' ')}
								>
									{link.label}
								</Link>
							)
						})}
					</nav>

					<button
						type="button"
						className="font-body text-2xl text-accent-white md:hidden"
						onClick={() => setIsMobileMenuOpen((open) => !open)}
						aria-expanded={isMobileMenuOpen}
						aria-label="Toggle navigation menu"
					>
						☰
					</button>
				</div>

				{isMobileMenuOpen && (
					<nav className="flex flex-col gap-3 border-t border-carbon-700 py-4 md:hidden">
						{navLinks.map((link) => {
							const isActive = isActivePath(pathname, link.to)

							return (
								<Link
									key={link.to}
									to={link.to}
									className={[
										'font-body text-sm uppercase tracking-widest',
										isActive
											? 'border-b-2 border-accent-amber pb-1 text-accent-white'
											: 'text-silver-400 transition-colors hover:text-silver-100',
									].join(' ')}
									onClick={() => setIsMobileMenuOpen(false)}
								>
									{link.label}
								</Link>
							)
						})}
					</nav>
				)}
			</div>
		</header>
	)
}
