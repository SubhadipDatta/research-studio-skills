import assert from "node:assert/strict"
import { readFileSync } from "node:fs"

// Import the standalone .js payload as ESM even on Node versions defaulting to CommonJS.
const source = readFileSync("integrations/opencode/research-studio.js")
const {route, suggest, scan, article, listing, policy, default: plugin} = await import("data:text/javascript;base64," + source.toString("base64"))
const prompts = JSON.parse(readFileSync("tests/prompts.json"))
for (const [ids, prompt] of Object.entries(prompts)) assert.deepEqual(route(prompt), ids.split("+"))
for (const prompt of ["Good morning!", "What is 2 + 2?", "No skills please. Analyze the data.",
  "Without using any skills, explain uncertainty.", "@code-review analyze the data."]) {
  assert.deepEqual(route(prompt), [], prompt)
}
for (const [prompt, expected] of [
  ["Find recent journal articles on urban cooling", "research-discovery"],
  ["Review this manuscript for potential bias", "scientific-review"],
  ["Compare repeated measurements", "data-analysis"],
  ["Revise my abstract for the new audience", "research-writing"],
  ["Prepare a GIS map", "geospatial-intelligence"],
  ["Build a web app", "software-engineering"],
]) assert.ok(route(prompt).includes(expected), prompt)
let hook
await plugin.setup({session:{async hook(name, fn) {assert.equal(name,"context"); hook=fn}}})
assert.equal(hook, suggest)
const user = {role:"user", content:[{type:"text",text:"Summarize paired observations"}]}
const event = {agent:"plan", system:[], tools:{skill:{description:"data-analysis"}},messages:[user]}
for (const patch of [{agent:"other"}, {tools:{}}, {messages:[]}, {tools:{skill:{description:""}}},
                     {messages:[user,{role:"tool",content:user.content}]}]) {
  const test = structuredClone({...event,...patch})
  hook(test)
  assert.deepEqual(test.system, [])
}
for (const agent of ["build","plan"]) {
  const test = structuredClone({...event,agent})
  hook(test)
  assert.match(test.system[0].text, /data-analysis/)
  assert.deepEqual(test.messages,event.messages)
  assert.deepEqual(test.tools,event.tools)
}
const wrf = {role:"user",content:[{type:"text",text:"Find 5 recent WRF papers, Scopus indexed and peer reviewed"}]}
for (const messages of [[wrf],[wrf,{role:"tool",content:user.content}]]) {
  const e={agent:"build",messages,system:[],tools:{skill:{description:"research-discovery"},websearch:{},webfetch:{}}}
  hook(e)
  assert.ok(e.tools.webfetch && !e.tools.websearch)
}
for (const text of ["Use Parallel Web Search to find WRF articles", "Find recent WRF articles"]) {
  const tools={websearch:{}}
  if (text.startsWith("Use")) tools.webfetch={}
  hook({agent:"plan",messages:[{role:"user",content:[{type:"text",text}]}],system:[],tools})
  assert.ok(tools.websearch)
}
const neutral = {agent:"plan",messages:[user,{role:"tool",content:wrf.content}],system:[],
  tools:{skill:{description:"data-analysis"},websearch:{},webfetch:{}}}
hook(neutral)
assert.ok(neutral.tools.websearch)
assert.deepEqual(route("Design a conference poster and a thumbnail"),["design-visualization"])
assert.deepEqual(route("Edit raw footage with subtitles"),["documentary-production"])
assert.deepEqual(route("Use keyframes to create motion graphics"),["animation-motion"])
assert.deepEqual(route("Find papers on quantum computing"),["research-discovery"])
assert.deepEqual(route("Explain interstellar motion"),["astronomy-dynamics"])
assert.deepEqual(route("Analyze solar system orbits and animate the results"),["animation-motion","astronomy-dynamics"])
assert.deepEqual(route("Check a survival analysis"),["data-analysis"])
assert.deepEqual(route("Review the history of commits"),[])
assert.deepEqual(route("Analyze a literary text using close reading"),["humanities-research"])
assert.deepEqual(route("Design a quantum circuit"),["quantum-computing"])
assert.deepEqual(route("Compare the physics of waves"),["physics-modeling"])
assert.deepEqual(route("Derive a trigonometric identity"),["mathematical-methods"])

for (const [prompt, expected] of [
  ["Find papers on human rights and informed consent", ["research-discovery"]],
  ["No skills please. Check human rights.", []],
  ["Check copyright and reuse permissions", ["ethics-human-rights"]],
  ["Design a survey and assess informed consent", ["ethics-human-rights", "research-planning"]],
  ["Assess re-identification in a GIS map", ["ethics-human-rights","geospatial-intelligence"]],
  ["Run an ethics review", ["ethics-human-rights"]],
  ["Calculate 3 + 1", []],
]) assert.deepEqual(route(prompt), expected, prompt)
let native
await plugin.setup({session:{async hook(){}},tool:{async transform(fn){fn({add(t){native=t}})}},permission:{async assert(){}}})
assert.equal(native.name,"literature_scan")
for(const text of ["Find papers, no network","Find papers with two requests","Analyze a poem"]) {
  const e={agent:"build",system:[],messages:[{role:"user",content:[{type:"text",text}]}],tools:{literature_scan:{},webfetch:{}}}
  hook(e)
  assert.ok(!e.tools.literature_scan)
}
const policyText="User-agent: *\nCrawl-delay: 2"
assert.equal(policy(policyText),2000)
assert.throws(()=>policy(policyText+"\nDisallow: /"))
assert.throws(()=>policy("<html>challenge</html>"))

const journal="https://hess.copernicus.org"
const link=journal+"/articles/29/123/2025/"
const id="10.5194/hess-29-123-2025"
const card='<div class="published-date"> 04 Nov 2025</div><a class="article-title" href="'+link+'">Flood prediction &amp; modeling</a><div>https://doi.org/'+id+',</div>'
const meta=(k,v)=>'<meta name="citation_'+k+'" content="'+v+'"/>'
const paper=meta("title","Flood prediction &amp; modeling")+meta("publication_date","2025/11/04")+meta("doi",id)
const lead=listing(card,journal)[0]
assert.equal(lead.date,"2025-11-04")
assert.equal(lead.title,"Flood prediction & modeling")
for (const url of ["https://example.org/articles/29/123/2025/","http://127.0.0.1/","//other.org/",link+"?x=1",link+"../",link+"%3A"]) {
  assert.equal(listing(card.replace(link,url),journal).length,0)
}
assert.throws(()=>article(paper.replace("11/04","11/05"),lead))
assert.throws(()=>article(paper.replace(id,"10.1234/different"),lead))
const context={signal:new AbortController().signal,agent:"plan"}
const input={query:"flood forecasting",year:2025,limit:2}
const permit=async()=>{}
let calls=0
const fetchFixture=async url=>{
  calls++
  if (url===journal+"/articles/29/") return card+card
  if (url===link) return paper
  throw Error("HTTP 403 or unexpected format")
}
await assert.rejects(scan(input,context,async()=>{throw Error("denied")},fetchFixture),/denied/)
assert.equal(calls,0)
const result=await scan(input,context,permit,fetchFixture)
assert.equal(calls,4)
assert.equal(result.records.length,1)
assert.equal(result.logs.filter(l=>l.error).length,2)
assert.equal(result.records[0].doi,id)
assert.ok(!JSON.stringify(result).includes("<meta"))
assert.equal((await scan(input,context,permit,async()=>"<html>Access denied</html>")).records.length,0)
for (const invalid of [{year:5000},{limit:0},{limit:6},{query:"https://example.com"},{query:""}]) {
  await assert.rejects(scan({...input,...invalid},context,permit,fetchFixture))
}
const abort=new AbortController()
abort.abort()
await assert.rejects(scan(input,{signal:abort.signal},permit,fetchFixture))
console.log("Routing and offline HTML checks passed")
