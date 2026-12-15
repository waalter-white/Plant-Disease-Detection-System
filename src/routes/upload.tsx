import { createFileRoute } from '@tanstack/react-router'
import { UploadPage } from '../pages/Pages'
export const Route = createFileRoute('/upload')({head:()=>({meta:[{title:'Upload a Leaf — Plantly'},{name:'description',content:'Select and preview a plant image in the Plantly prototype.'}]}),component:UploadPage})
