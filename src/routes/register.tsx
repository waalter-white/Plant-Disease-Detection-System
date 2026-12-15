import { createFileRoute } from '@tanstack/react-router'
import { RegisterPage } from '../pages/Pages'
export const Route = createFileRoute('/register')({head:()=>({meta:[{title:'Create Account — Plantly'},{name:'description',content:'Preview the Plantly registration screen. Account creation is unavailable.'}]}),component:RegisterPage})
