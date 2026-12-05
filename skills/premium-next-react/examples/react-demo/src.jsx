import React, { useRef } from 'react'
import { createRoot } from 'react-dom/client'
import gsap from 'gsap'
import { ScrollTrigger } from 'gsap/ScrollTrigger'
import { useGSAP } from '@gsap/react'
import './style.css'

gsap.registerPlugin(ScrollTrigger, useGSAP)
const stories = [
 ['receiver','01 / Field instrument','Know where a signal comes from.','[Fictional concept] Tideline is a direction-finding receiver for field recording crews. Follow a bearing instead of guessing which ridge interrupted a link.','material-state',false],
 ['interference','02 / The problem','A strong signal can lie.','When a reflection arrives from the wrong direction, strength alone can send a team around the wrong side of a hill.','comparison',false],
 ['bearing','03 / The method','Trace the bearing, then verify it.','Save an initial direction, shift your observation point, and compare the two bearings before walking.','path-story',true],
 ['field-kit','04 / The kit','Pack only what you need.','A receiver, a directional loop and a paper field log keep this example kit focused on one job.','construction',false],
 ['trail','05 / A field run','Three checks from ridge to ridge.','Mark the first location, cross-check away from the reflection, and write down the agreed direction.','sequence',true],
 ['notes','06 / Record keeping','Keep the conditions with the result.','Record wind, terrain and time beside each bearing. A number without its conditions is hard to interpret later.','annotation',false],
 ['limits','07 / Limits','A bearing is not a distance.','An isolated reading cannot locate a source precisely. Use the documentation to plan another observation.','boundary',false],
 ['field-guide','08 / Next step','Start with a paper route.','Before using equipment, identify safe stops and decide what result would make you change direction.','closure',false]
]
const marks = Array.from({length:80}, (_,i) => [22 + (i*47)%255, 27 + (i*31)%135, i%7 === 0 ? 1.3 : .6])
function Art({index}) {
 return <svg className="art" aria-hidden="true" focusable="false" viewBox="0 0 300 200" data-illustration>
 <path d="M18 22H282V176H18Z M18 54H282 M18 146H282 M48 22V176 M250 22V176" fill="none" stroke="#344d47"/>
 {index===0 ? <>
  <g fill="#86b7a5" opacity=".38">{marks.map(([x,y,r],i)=><circle key={i} cx={x} cy={y} r={r}/>)}</g>
  <path d="M76 55 204 45 229 66 217 142 100 154 68 125Z" fill="#263e37" stroke="#b8cb9a" strokeWidth="2"/>
  <path d="M85 71 203 60 208 119 94 134Z" fill="#161c19" stroke="#7b9c89"/>
  <path data-motion d="M103 101 120 92 136 104 158 78 184 88 196 76" fill="none" stroke="#f1ad75" strokeWidth="3" pathLength="100"/>
  <path data-response d="M220 60 244 44 262 40 M220 70 245 54 263 51" fill="none" stroke="#b8cb9a" strokeWidth="2"/>
 </> : <>
  {index%2===0 ? <path d="M32 141 88 69 148 130 221 41 268 89" stroke="#668d79" fill="none" strokeWidth="2"/> : <path d="M40 127Q125 30 259 88M40 143Q125 46 259 104" stroke="#668d79" fill="none" strokeWidth="2"/>}
  <path data-motion d={index%2===0?'M38 148 103 94 160 104 226 56 262 73':'M38 131Q132 40 263 93'} pathLength="100" fill="none" stroke="#f1ad75" strokeWidth="3"/>
  <circle data-response cx={index%2===0?262:263} cy={index%2===0?73:93} r={5+index%3} fill="#d6e4a8"/>
 </>}
 </svg>
}
function Section({data,index}) {
 const host=useRef(null)
 const [id, label, title, copy, family, scrub]=data
 useGSAP(()=>{
  const media=gsap.matchMedia()
  media.add('(prefers-reduced-motion: no-preference)',()=>{
   const el=host.current
   const trace=el.querySelector('[data-motion]')
   const response=el.querySelector('[data-response]')
   const timeline=gsap.timeline(index===0?{}:{scrollTrigger:{
     id,trigger:el,start:scrub?'top 58%':'top 42%',
     end:'bottom 45%',scrub:scrub?0.3:false,once:!scrub
   }})
   if (scrub || index===0 || index===6) timeline.fromTo(trace,{strokeDasharray:'100',strokeDashoffset:100},{strokeDashoffset:0,ease:scrub?'none':'power2.inOut',duration:.75})
   else if(index===1 || index===4) timeline.fromTo(trace,{opacity:.25,x:-12},{opacity:1,x:0,duration:.53,ease:'power3.out'})
   else if(index===3 || index===7) timeline.fromTo(trace,{scaleX:.78,transformOrigin:'50% 50%'},{scaleX:1,duration:.55,ease:'power2.out'})
   else timeline.fromTo(trace,{y:9,opacity:.5},{y:0,opacity:1,duration:.46,ease:'power2.out'})
   timeline.fromTo(response,{opacity:.15},{opacity:1,duration:.27,ease:'power2.out'},'-=0.14')
  })
  return () => media.revert()
 },{scope:host})
 return <section id={id} ref={host} data-motion-section={family} aria-labelledby={id+'-title'}>
   <div><p className="index">{label}</p>{index===0?<h1 id={id+'-title'}>{title}</h1>:<h2 id={id+'-title'}>{title}</h2>}
   <p>{copy}</p>{index===0 && <a className="cta" href="#field-guide">Read the field guide</a>}</div><Art index={index}/>
 </section>
}
function App(){
 return <><header><a href="#receiver" aria-label="Tideline, home">Tideline<span>.</span></a><a href="#limits">Operating limits</a></header><main>{stories.map((story,i)=><Section key={story[0]} data={story} index={i}/>)}</main><footer>Fictional product · Original procedural SVG · Illustration contains no controls.</footer></>
}
createRoot(document.getElementById('root')).render(<App/>)
