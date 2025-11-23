export const API = (path: string) => {
const base = process.env.NEXT_PUBLIC_API_BASE || ''
return `${base}${path}`
}

export async function json<T>(res: Response): Promise<T> {
if (!res.ok) {
const msg = await res.text().catch(() => '')
throw new Error(`API ${res.status}: ${msg || res.statusText}`)
}
return res.json() as Promise<T>
}
