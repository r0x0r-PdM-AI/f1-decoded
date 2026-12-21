import { useState } from 'react'
import type { Driver } from '../api/index'

type PhotoFields = Pick<
  Driver,
  'name' | 'photo_url' | 'photo_credit' | 'photo_license' | 'photo_license_url' | 'photo_source_url'
>

type DriverPhotoProps = {
  driver: PhotoFields
  className: string
  imgClassName: string
}

// Shows the driver's Wikimedia Commons photo, or the grey placeholder when there
// is no freely licensed photo or the image fails to load.
export default function DriverPhoto({ driver, className, imgClassName }: DriverPhotoProps) {
  // Remember which URL failed, so moving to another driver tries their photo.
  const [failedUrl, setFailedUrl] = useState<string | null>(null)

  if (!driver.photo_url || failedUrl === driver.photo_url) {
    return (
      <div className={`${className} flex items-center justify-center rounded bg-carbon-700 text-xs text-silver-600`}>
        Photo
      </div>
    )
  }

  const credit = [driver.photo_credit, driver.photo_license].filter(Boolean).join(' · ')

  return (
    <img
      src={driver.photo_url}
      alt={driver.name}
      title={credit ? `Photo: ${credit} via Wikimedia Commons` : undefined}
      loading="lazy"
      onError={() => setFailedUrl(driver.photo_url)}
      className={`${className} ${imgClassName} rounded bg-carbon-700`}
    />
  )
}

// The credit the photo's licence asks for: author, licence and a link to the file.
export function PhotoCredit({ driver }: { driver: PhotoFields }) {
  if (!driver.photo_url) return null

  const linkClass = 'underline decoration-silver-600 hover:text-silver-100'

  return (
    <p className="mt-2 font-body text-xs text-silver-600">
      Photo:{' '}
      {driver.photo_source_url ? (
        <a href={driver.photo_source_url} target="_blank" rel="noopener noreferrer" className={linkClass}>
          {driver.photo_credit ?? 'Wikimedia Commons'}
        </a>
      ) : (
        driver.photo_credit ?? 'Wikimedia Commons'
      )}
      {driver.photo_license ? (
        <>
          {' · '}
          {driver.photo_license_url ? (
            <a href={driver.photo_license_url} target="_blank" rel="noopener noreferrer" className={linkClass}>
              {driver.photo_license}
            </a>
          ) : (
            driver.photo_license
          )}
        </>
      ) : null}
      {driver.photo_credit ? ' · via Wikimedia Commons' : null}
    </p>
  )
}
