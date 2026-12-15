import { createFileRoute } from '@tanstack/react-router'
import { ResultsPage } from '../pages/Pages'
export const Route = createFileRoute('/results')({head:()=>({meta:[{title:'Image Review — Plantly'},{name:'description',content:'Review the selected plant image and unavailable analysis states.'}]}),component:ResultsPage})
