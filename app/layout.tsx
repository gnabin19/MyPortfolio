import type { Metadata } from 'next';
import './globals.css';
export const metadata:Metadata={metadataBase:new URL('https://nabin-gupta-portfolio.leafy-drake-0970.chatgpt.site'),title:'Nabin Gupta — Presence, in every frame.',description:'Nabin Gupta. Leeds-based fashion, editorial and commercial model. Explore the portfolio, measurements and booking enquiries.',openGraph:{title:'Nabin Gupta — Model',description:'Presence, in every frame.',images:['/photos/42.webp']}};
// Browser extensions can add body attributes before React hydrates.
// Suppress only this element; descendants retain hydration validation.
export default function RootLayout({children}:{children:React.ReactNode}){return <html lang="en"><body suppressHydrationWarning>{children}</body></html>}
