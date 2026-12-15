import { createRootRoute, HeadContent, Outlet, Scripts } from '@tanstack/react-router'
import { PlantlyProvider } from '../context/PlantlyContext'
import { SiteLayout } from '../components/SiteLayout'
import '../styles.css'
export const Route = createRootRoute({
  head: () => ({ meta: [{ title: 'Plantly — Healthy plants, smarter growing' }, { name: 'description', content: 'A standalone visual prototype for plant image screening education and plant care.' }] }),
  component: Root
})
function Root() { return <html lang="en"><head><HeadContent /></head><body><PlantlyProvider><SiteLayout><Outlet /></SiteLayout></PlantlyProvider><Scripts /></body></html> }
