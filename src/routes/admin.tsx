import { createFileRoute } from '@tanstack/react-router'
import { AdminPage } from '../pages/Pages'
export const Route = createFileRoute('/admin')({head:()=>({meta:[{title:'Admin Dashboard — Plantly'},{name:'description',content:'Administration dashboard preview with unavailable data states.'}]}),component:AdminPage})
