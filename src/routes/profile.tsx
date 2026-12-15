import { createFileRoute } from '@tanstack/react-router'
import { ProfilePage } from '../pages/Pages'
export const Route = createFileRoute('/profile')({head:()=>({meta:[{title:'Your Profile — Plantly'},{name:'description',content:'Account profile placeholder for the Plantly prototype.'}]}),component:ProfilePage})
