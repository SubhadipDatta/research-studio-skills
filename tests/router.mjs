import assert from "node:assert/strict"
import { readFileSync } from "node:fs"

// Import the standalone .js payload as ESM even on Node versions defaulting to CommonJS.
const source = readFileSync("integrations/opencode/research-studio.js")
const {route, suggest, default: plugin} = await import("data:text/javascript;base64," + source.toString("base64"))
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
console.log("Routing checks passed")
