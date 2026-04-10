import { useEffect, useState } from 'react'

export function useApi(url) {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    let active = true

    async function run() {
      try {
        setLoading(true)
        const response = await fetch(url)
        const payload = await response.json()
        if (active) {
          setData(payload)
          setError(null)
        }
      } catch (err) {
        if (active) setError(err)
      } finally {
        if (active) setLoading(false)
      }
    }

    run()
    return () => {
      active = false
    }
  }, [url])

  return { data, loading, error }
}
