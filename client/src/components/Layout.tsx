import type { ReactNode } from 'react'
import Nav from './Nav'
import Footer from './Footer'

interface LayoutProps {
	children: ReactNode
}

export default function Layout({ children }: LayoutProps) {
	return (
		<div className="min-h-screen flex flex-col bg-carbon-950">
			<Nav />
			<main className="flex-1">
				<div className='mx-auto max-w-7xl px-6 lg:px-8'>
				{children}
				</div>
			</main>
			<Footer />
		</div>
	)
}
