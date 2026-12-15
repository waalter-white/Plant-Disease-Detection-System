import { createFileRoute } from '@tanstack/react-router'
import { CarePage } from '../pages/Pages'
export const Route = createFileRoute('/care')({head:()=>({meta:[{title:'Plant Care Tips — Plantly'},{name:'description',content:'General educational guidance for watering, light, soil, hygiene, and prevention.'}]}),component:CarePage})
