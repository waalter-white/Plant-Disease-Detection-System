import { createFileRoute } from '@tanstack/react-router'
import { LoginPage } from '../pages/Pages'
export const Route = createFileRoute('/login')({head:()=>({meta:[{title:'Log in — Plantly'},{name:'description',content:'Preview the Plantly sign-in screen. Authentication is not connected.'}]}),component:LoginPage})
