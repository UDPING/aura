// Run from the repository root. Pass an installed skill directory to test that copy.
const { chromium, webkit } = require('playwright')
const assert = require('node:assert/strict')
const { resolve } = require('node:path')
const { pathToFileURL } = require('node:url')

const example = name => pathToFileURL(resolve(process.argv[2] || 'skills/aura', 'references', name+'.html')).href
async function checkLayout(page) {
  const overflow = await page.evaluate(() => [...document.querySelectorAll('main, header, article, button, .result, .choice, #detail, dialog, .journey')]
    .filter(el => el.clientWidth && el.scrollWidth > el.clientWidth + 2)
    .map(el => el.id || el.className || el.tagName))
  assert.deepEqual(overflow, [])
  assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth))
}
async function checkAccessibility(page) {
  const issues = await page.evaluate(async () => (await axe.run()).violations.map(issue => ({
    id: issue.id, elements: issue.nodes.map(n => n.target)
  })))
  assert.deepEqual(issues, [])
}
async function dispatch(page, level, width) {
  const rebuilt = level === 3
  const market = page.locator('#R-205')
  const open = async () => {
    await market.press('Enter')
    if (rebuilt) await page.click('#review')
    assert(await page.isVisible('dialog'))
  }
  await page.setViewportSize({width, height:720})
  await page.goto(example('dispatch'))
  await page.locator('nav button').nth(level).click()
  await checkLayout(page)
  await page.selectOption('#access','Viewer')
  if (rebuilt) {
    await market.click()
    assert.equal(await page.locator('#review').count(),0)
  } else assert.equal(await page.locator('article button:disabled').count(),3)
  await page.selectOption('#access','Dispatcher')
  if (rebuilt) {
    await page.click('#R-206')
    assert.equal(await page.locator('#review').count(),0)
    await market.click()
    await page.check('[value="1"]')
    assert.match(await page.innerText('#outcome'),/14 min late/)
  } else assert(await page.isDisabled('#R-206'))
  await open()
  if (!rebuilt) await page.check('[value="1"]')
  assert.match(await page.innerText('#preview'),/14:39/)
  await page.keyboard.press('Escape')
  assert.equal(await page.evaluate(()=>document.activeElement.id),rebuilt?'review':'R-205')
  assert.match(await page.innerText('#jobs'),/14:51/)
  await page.check('#fail')
  if (rebuilt) await page.check('[value="0"]')
  await open()
  if (!rebuilt) await page.check('[value="0"]')
  assert.match(await page.innerText('#preview'),/14:29/)
  await page.click('#apply')
  assert.equal(await page.innerText('#apply'),'Retry')
  assert.equal(await page.evaluate(()=>events.length),0)
  await checkLayout(page)
  if (width === 320) {
    await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')})
    await checkAccessibility(page)
  }
  await page.click('#apply')
  assert.deepEqual(await page.evaluate(()=>events),[{route:'R-205',driver:'D-12',via:'South bridge',eta:869}])
  assert.match(await page.innerText('#receipt'),/14:29/)
  await page.locator('nav button').nth(3).click()
  assert.match(await market.innerText(),/\+4 min/)
  await market.click()
  assert.equal(await page.locator('#review').count(),0)
  await page.click('#R-204')
  await page.click('#review')
  await page.click('#apply')
  assert.match(await page.innerText('#R-204'),/2 min early/)
  assert.equal(await page.evaluate(()=>events.length),2)
  await page.click('#reset')
  assert.match(await market.innerText(),/\+26 min/)
  // The slower alternative leaves a completed job later than a pending job.
  await page.check('[value="1"]')
  await page.click('#review')
  await page.click('#apply')
  assert.deepEqual(await page.evaluate(()=>events),[{route:'R-205',driver:'D-12',via:'Canal Street',eta:879}])
  assert.deepEqual(await page.locator('#jobs button').evaluateAll(rows=>rows.map(row=>row.id)),
    ['R-204','R-205','R-206'])
  assert.equal(await market.getAttribute('aria-pressed'),'true')
  assert.match(await page.innerText('#detail'),/14:39/)
  await page.locator('nav button').nth(2).click()
  assert.deepEqual(await page.locator('#jobs button').evaluateAll(rows=>rows.map(row=>row.id)),
    ['R-204','R-205','R-206'])
  if (width === 320) await checkAccessibility(page)
  await page.evaluate(()=>document.documentElement.style.fontSize='200%')
  for (const w of [320,641,1024,1300]) {
    await page.setViewportSize({width:w,height:620})
    await checkLayout(page)
  }
}
async function picker(p, lang) {
  await p.setViewportSize({width:320,height:650})
  await p.emulateMedia({colorScheme:'light',reducedMotion:'reduce'})
  const field = p.locator('#search')
  const save = p.locator('#save')
  const current = p.locator('#current')
  const status = p.locator('#status')
  const key = k => field.press(k)
  // Re-enter the fixture even when only the URL fragment would change.
  await p.goto('about:blank')
  await p.goto(example('picker')+'#retry')
  await p.addScriptTag({path:require.resolve('axe-core/axe.min.js')})
  await p.selectOption('#locale',lang)
  assert.equal(await p.locator('html').getAttribute('dir'),['fa','ar'].includes(lang)?'rtl':'ltr')
  await field.fill('unmatched')
  assert(await status.innerText())
  assert.equal(await field.getAttribute('aria-expanded'),'false')
  assert(await save.isDisabled())
  await field.fill('')
  await checkAccessibility(p)
  await key('ArrowUp')
  assert.equal(await field.getAttribute('aria-activedescendant'),'D-15')
  await key('Escape')
  assert.equal(await field.getAttribute('aria-activedescendant'),null)
  await field.fill(({tr:'ipek',ar:'D-١٢',fa:'D-۱۲',en:'D-12'})[lang])
  assert.equal(await p.locator('#options').evaluate(el=>getComputedStyle(el).animationName),'none')
  await key('ArrowDown')
  assert.equal(await field.getAttribute('aria-activedescendant'),'D-12')
  assert(await save.isDisabled())
  await key('Enter')
  assert.equal(await field.inputValue(),'İpek')
  assert.equal(await p.innerText('#choice'),'D-12')
  await field.click()
  await key('ArrowDown')
  assert.equal(await field.getAttribute('aria-activedescendant'),'D-13')
  await key('Tab')
  assert.equal(await field.getAttribute('aria-expanded'),'false')
  assert.equal(await p.innerText('#choice'),'D-12')
  await field.click()
  await save.click()
  assert((await current.innerText()).includes('D-11'))
  const failed = await status.innerText()
  assert(failed)
  await checkLayout(p)
  await p.selectOption('#locale',lang==='en'?'ar':'en')
  assert(await status.innerText())
  assert.notEqual(await status.innerText(),failed)
  assert.equal(await p.innerText('#choice'),'D-12')
  await p.selectOption('#locale',lang)
  await save.click()
  assert((await current.innerText()).includes('D-12'))
  assert(await save.isDisabled())
  await field.tap()
  await p.locator('#D-13').tap()
  assert.equal(await field.inputValue(),'مالك')
  assert.equal(await p.innerText('#choice'),'D-13')
  await p.emulateMedia({colorScheme:'dark',reducedMotion:'no-preference'})
  await checkAccessibility(p)
  await field.fill('IŞIK')
  await key('ArrowDown')
  await key('Enter')
  assert.equal(await p.innerText('#choice'),'D-14')
  await p.setViewportSize({width:320,height:480})
  await p.addStyleTag({content:'html{font-size:200%}'})
  await field.click()
  await checkLayout(p)
  await key('ArrowDown')
  await key('Enter')
  assert.equal(await p.innerText('#choice'),'D-15')
}

async function instruments(p) {
  await p.setViewportSize({width:320,height:610})
  await p.goto(example('tide'))
  await p.addScriptTag({path:require.resolve('axe-core/axe.min.js')})
  await p.locator('[data-time="480"]').click()
  assert.equal(await p.innerText('#clock'),'23:00')
  const t = p.locator('#time')
  for(let i=0;i<12;i++) await t.press('ArrowRight')
  assert.equal(await p.innerText('#clock'),'00:00')
  assert.match(await t.getAttribute('aria-valuetext'),/next day/)
  assert.equal(await p.locator('#index').getAttribute('transform'),'translate(270 0)')
  await t.press('End')
  assert.equal(await p.innerText('#clock'),'03:00')
  await p.locator('[data-time="120"]').click()
  assert.equal(await p.innerText('#direction'),'Low tide')
  const plot = await t.boundingBox()
  await p.mouse.move(plot.x+plot.width/6,plot.y+10)
  await p.mouse.down()
  await p.mouse.move(plot.x+plot.width*2/3,plot.y+10,{steps:8})
  await p.mouse.up()
  assert.equal(await p.innerText('#clock'),'23:00')
  for (const size of ['100%', '200%']) {
    await p.evaluate(value => document.documentElement.style.fontSize=value,size)
    for (const width of [320,360,462,820]) {
      await p.setViewportSize({width,height:610})
      await checkLayout(p)
      const ticks = await p.locator('.axis').evaluate(el=>{
        const box=el.getBoundingClientRect()
        return Array.from(el.children,(span,i)=>{
          const r=span.getBoundingClientRect()
          const anchor=i===0?r.left:i===4?r.right:(r.left+r.right)/2
          return {top:r.top, left:r.left,right:r.right,offset:anchor-box.left-box.width*i/4}
        }).filter(t=>t.right>t.left)
      })
      assert(ticks.length>=3)
      ticks.forEach((v,i)=>{
        assert(Math.abs(v.offset)<1 && v.top===ticks[0].top,JSON.stringify(ticks))
        if(i>0) assert(v.left>ticks[i-1].right)
      })
    }
    await checkAccessibility(p)
  }
  await p.goto(example('lamp'))
  await p.emulateMedia({reducedMotion:'no-preference'})
  await p.addScriptTag({path:require.resolve('axe-core/axe.min.js')})
  await p.locator('#brightness').press('ArrowRight')
  await p.evaluate(()=>{
    const power=document.querySelector('#power')
    power.click()
    requestAnimationFrame(()=>{power.click();document.querySelectorAll('[data-rgb]')[2].click()})
  })
  await p.waitForFunction(()=>document.querySelector('#scene').style.color==='rgb(166, 211, 255)')
  assert.equal(await p.innerText('output'),'83%')
  await p.emulateMedia({reducedMotion:'reduce'})
  await p.locator('#power').tap()
  assert.equal(await p.innerText('output'),'Off')
  assert(await p.locator('[data-light]').evaluateAll(els=>els.every(el=>el.style.opacity==='0')))
  await p.locator('#power').tap()
  assert.equal(await p.innerText('output'),'83%')
  await p.setViewportSize({width:320,height:610})
  await p.evaluate(()=>document.documentElement.style.fontSize='200%')
  await checkLayout(p)
  await checkAccessibility(p)
}

async function suite(engine, options) {
  const browser = await engine.launch(options)
  try {
    const page = await browser.newPage({hasTouch:true, reducedMotion:'reduce'})
    const errors = []
    page.on('pageerror', error => errors.push(error.message))
    page.setDefaultTimeout(4000)
    for (const width of [320,1100]) {
      for (let level=0;level<=3;level++) await dispatch(page,level,width)
    }
    for (const lang of ['en','fa','ar','tr']) await picker(page,lang)
    await instruments(page)
    assert.deepEqual(errors,[])
    console.log(engine.name(), 'passed 8 dispatch comparisons, 4 language flows, Tide and Opal')
  } finally {
    await browser.close()
  }
}
async function main() {
  await suite(chromium, {channel:process.env.CHROME || undefined})
  await suite(webkit, {executablePath:process.env.WEBKIT || undefined})
}
main().catch(error => {
  console.error(error)
  process.exitCode = 1
})
