import type { ButtonHTMLAttributes, ReactNode } from 'react'
export function Button({children,className='',...props}:ButtonHTMLAttributes<HTMLButtonElement>&{children:ReactNode}){return <button className={`button ${className}`} {...props}>{children}</button>}
export function Eyebrow({children}:{children:ReactNode}){return <div className="eyebrow"><span/> {children}</div>}
export function SectionTitle({eyebrow,title,body,center=false}:{eyebrow?:string,title:string,body?:string,center?:boolean}){return <div className={`section-title ${center?'center':''}`}>{eyebrow&&<Eyebrow>{eyebrow}</Eyebrow>}<h2>{title}</h2>{body&&<p>{body}</p>}</div>}
export function Notice({children}:{children:ReactNode}){return <div className="notice">{children}</div>}
