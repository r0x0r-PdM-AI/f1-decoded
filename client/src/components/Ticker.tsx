import { useEffect, useRef, useState } from 'react'

const BASE_URL = 'http://127.0.0.1:5000/api'

const SPEED = 0.5

export default function Ticker() {
  const [items, setItems] = useState<{ text: string }[]>([])

  const containerRef = useRef<HTMLDivElement>(null)
  const tickerRef = useRef<HTMLDivElement>(null)
  const positionRef = useRef<number>(0)
  const rafRef = useRef<number | null>(null)
  const isDragging = useRef<boolean>(false)
  const dragStartX = useRef<number>(0)
  const dragStartPosition = useRef<number>(0)

  useEffect(() => {
    fetch(`${BASE_URL}/ticker`)
      .then((r) => r.json())
      .then((data: { items: { text: string }[] }) => setItems(data.items))
      .catch(() => {})
  }, [])

  useEffect(() => {
    if (items.length === 0) return

    function animate() {
      if (!isDragging.current && tickerRef.current) {
        positionRef.current -= SPEED
        const contentWidth = tickerRef.current.scrollWidth / 2
        if (Math.abs(positionRef.current) >= contentWidth) {
          positionRef.current = 0
        }
        tickerRef.current.style.transform = `translateX(${positionRef.current}px)`
      }
      rafRef.current = requestAnimationFrame(animate)
    }

    rafRef.current = requestAnimationFrame(animate)

    return () => {
      if (rafRef.current !== null) {
        cancelAnimationFrame(rafRef.current)
      }
    }
  }, [items])

  function handleMouseDown(e: React.MouseEvent) {
    isDragging.current = true
    dragStartX.current = e.clientX
    dragStartPosition.current = positionRef.current
  }

  function handleMouseMove(e: React.MouseEvent) {
    if (!isDragging.current || !tickerRef.current) return
    const delta = e.clientX - dragStartX.current
    positionRef.current = dragStartPosition.current + delta
    tickerRef.current.style.transform = `translateX(${positionRef.current}px)`
  }

  function handleMouseUp() {
    isDragging.current = false
  }

  function handleMouseLeave() {
    isDragging.current = false
  }

  function handleTouchStart(e: React.TouchEvent) {
    isDragging.current = true
    dragStartX.current = e.touches[0].clientX
    dragStartPosition.current = positionRef.current
  }

  function handleTouchMove(e: React.TouchEvent) {
    if (!isDragging.current || !tickerRef.current) return
    const delta = e.touches[0].clientX - dragStartX.current
    positionRef.current = dragStartPosition.current + delta
    tickerRef.current.style.transform = `translateX(${positionRef.current}px)`
  }

  function handleTouchEnd() {
    isDragging.current = false
  }

  if (items.length === 0) return null

  return (
    <div
      ref={containerRef}
      className="overflow-hidden bg-carbon-800 border-b border-carbon-700 cursor-grab select-none"
      onMouseDown={handleMouseDown}
      onMouseMove={handleMouseMove}
      onMouseUp={handleMouseUp}
      onMouseLeave={handleMouseLeave}
      onTouchStart={handleTouchStart}
      onTouchMove={handleTouchMove}
      onTouchEnd={handleTouchEnd}
    >
      <div ref={tickerRef} className="flex whitespace-nowrap py-2">
        {[...items, ...items].map((item, i) => (
          <span
            key={i}
            className="mx-8 font-body text-xs uppercase tracking-widest text-silver-400"
          >
            <span className="mr-3 text-accent-amber">·</span>
            {item.text}
          </span>
        ))}
      </div>
    </div>
  )
}
