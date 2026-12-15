import { createFileRoute } from '@tanstack/react-router'
import { HistoryPage } from '../pages/Pages'
export const Route = createFileRoute('/history')({head:()=>({meta:[{title:'Prediction History — Plantly'},{name:'description',content:'Empty prediction history state for the Plantly prototype.'}]}),component:HistoryPage})
