import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import type { ReactNode } from 'react'
type PlantlyState = { file: File | null; previewUrl: string | null; setFile: (file: File | null) => void }
const Context = createContext<PlantlyState | null>(null)
export function PlantlyProvider({ children }: { children: ReactNode }) {
  const [file, setSelectedFile] = useState<File | null>(null)
  const [previewUrl, setPreviewUrl] = useState<string | null>(null)
  useEffect(() => { if (!file) { setPreviewUrl(null); return }; const url = URL.createObjectURL(file); setPreviewUrl(url); return () => URL.revokeObjectURL(url) }, [file])
  const value = useMemo(() => ({ file, previewUrl, setFile: setSelectedFile }), [file, previewUrl])
  return <Context.Provider value={value}>{children}</Context.Provider>
}
export function usePlantly() { const value = useContext(Context); if (!value) throw new Error('usePlantly must be used inside PlantlyProvider'); return value }
