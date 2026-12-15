import { createFileRoute } from '@tanstack/react-router'
import { HomePage } from '../pages/Pages'
export const Route = createFileRoute('/')({ head:()=>({meta:[{title:'Plantly — Healthy plants, smarter detection'},{name:'description',content:'Explore the Plantly plant-health screening and care education prototype.'}]}), component:HomePage })
