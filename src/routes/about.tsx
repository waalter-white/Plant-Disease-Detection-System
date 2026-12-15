import { createFileRoute } from '@tanstack/react-router'
import { AboutPage } from '../pages/Pages'
export const Route = createFileRoute('/about')({head:()=>({meta:[{title:'About Plantly — Project and Model Scope'},{name:'description',content:'Learn about Plantly’s single-disease focus: powdery mildew across multiple host plants, plus project limitations.'}]}),component:AboutPage})
