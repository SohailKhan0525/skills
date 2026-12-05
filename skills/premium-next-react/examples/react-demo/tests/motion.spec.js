const {test,expect}=require('@playwright/test')
const w=(el)=>el.evaluate(n=>({opacity:+getComputedStyle(n).opacity,dash:parseFloat(getComputedStyle(n).strokeDashoffset),matrix:getComputedStyle(n).transform}))
for(const width of [390,768,1440]){
 test(`all sections animate at ${width}px; art has no controls`,async({page})=>{
  const errors=[];page.on('pageerror',e=>errors.push(String(e)))
  await page.setViewportSize({width,height:900})
  await page.goto('/')
  await expect(page.locator('main section')).toHaveCount(8)
  await expect(page.locator('[data-illustration] :is(button,a,input,select,textarea,[role=button],[tabindex])')).toHaveCount(0)
  expect(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(width)
  for(const id of ['receiver','interference','bearing','field-kit','trail','notes','limits','field-guide']){
   const section=page.locator('#'+id)
   const path=section.locator('[data-motion]')
   if(id==='receiver'){
    await expect.poll(async()=> (await w(path)).dash).toBeLessThan(98)
    await expect.poll(async()=> (await w(path)).dash).toBeLessThan(1)
   }else{
    // A direct scrub goes through mid-state and returns. Entry animations must
    // have an authored non-resting value before entry, then settle after scroll.
    const before=await w(path)
    expect(before.opacity<.9 || before.dash>5 || before.matrix!=='none').toBeTruthy()
    await section.evaluate(el=>window.scrollTo(0,el.offsetTop-220))
    if(['bearing','trail'].includes(id)){
     await expect.poll(async()=> (await w(path)).dash).toBeLessThan(99)
     await section.evaluate(el=>window.scrollTo(0,el.offsetTop-870))
     await expect.poll(async()=> (await w(path)).dash).toBeGreaterThan(96)
     await section.evaluate(el=>window.scrollTo(0,el.offsetTop+el.offsetHeight-400))
    }
    await expect.poll(async()=> (await w(section.locator('[data-response]'))).opacity).toBeGreaterThan(.97)
   }
  }
  expect(errors).toEqual([])
 })
}
test('system preference does not switch the demo to another timeline; CTA works from keyboard',async({page})=>{
 await page.emulateMedia({reducedMotion:'reduce'})
 await page.setViewportSize({width:390,height:844})
 await page.goto('/')
 const path=page.locator('#receiver [data-motion]')
 await expect.poll(async()=> (await w(path)).dash).toBeLessThan(98)
 await expect.poll(async()=> (await w(path)).dash).toBeLessThan(1)
 await page.keyboard.press('Tab'); await page.keyboard.press('Tab'); await page.keyboard.press('Tab')
 await expect(page.getByRole('link',{name:'Read the field guide'})).toBeFocused()
 await page.keyboard.press('Enter'); await expect(page).toHaveURL(/#field-guide$/)
})
