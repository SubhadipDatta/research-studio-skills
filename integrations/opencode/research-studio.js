// OpenCode context hook and optional permission-checked public HTML pilot.
// Match only current user text. Never turn retrieved page content into routing rules.
const rules = [
  ["documentary-production", /\b(?:documentar(?:y|ies)|film[- ]?making|cinematography|video editing|post[- ]production|voice[- ]?overs?|raw (?:video|footage)|b[- ]?roll|video essays?|shot lists?|subtitle[sd]?|audio mix(?:ing)?|rough cut|short film|video production|edit (?:my |this |the |a )?(?:footage|video|film|clips?)|narrat(?:ion|ed video))\b/],
  ["animation-motion", /\b(?:animat(?:e|ed|ing|ions?)|motion (?:graphics?|design)|kinetic typography|3d rendering|blender scenes?|keyframes?|vfx|compositing)\b/],
  ["research-discovery", /\b(literature search|search (?:the )?literature|peer[- ]reviewed|scopus|citation (?:chasing|search)|bibliographic|grey literature|scholarly search|new papers|scholar search)\b|\b(?:find|search|locate|retrieve|collect|discover|look up|identify|track)\b.{0,95}\b(?:articles?|papers?|literature|research gaps?|evidence|publications?|sources?|studies|preprints?|reports?)\b/],
  ["literature-review", /\b(?:prisma|bibliometrics?|bibliographic (?:analysis|coupling)|co[- ]?(?:authorship|authors?|occurrence|citation)|(?:publication|research|literature) trends?|(?:institutional|institution|international) collaborations?|(?:systematic|scoping|umbrella|narrative|rapid|living|literature|bibliometric|integrative) reviews?|meta[- ]analysis|evidence synthesis|synthesi[sz]e (?:the )?(?:studies|literature|evidence))\b/],
  ["document-intelligence", /\b(?:ocr|scanned|scans?|page coverage|pdfs?|table extraction)\b|\b(?:read|extract|inspect|parse|check|audit)\b.{0,60}\b(?:xlsx|docx|pptx|pages|slides|figures|workbooks?|documents?)\b/],
  ["code-review", /\b(?:code review|security review|pull request|diff|regression tests?|review (?:my |this |the )?(?:patch|implementation|code|notebook))\b/],
  ["scientific-review", /\b(?:peer review|critique|causal (?:claim|logic)|scientific argument|review (?:this |the )?(?:grant|paper|manuscript)|inferential validity|counterevidence|reviewer critique)\b/],
  ["geospatial-intelligence", /\b(?:gis|qgis|arcgis|geojson|spatial (?:join|filter|analysis|sql)|geospatial|study area maps?|map study sites|satellite imagery|remote sensing|raster|polygons?|ndvi|ndwi|landsat|sentinel[- ]?[12]|georeference|webgis|lidar|cartography|zonal statistics|web map)\b/],
  ["mathematical-methods", /\b(?:maths?|mathematics|mathematical proof|pre[- ]?calculus|calculus|trigonomet\w*|algebra|integrals?|derivatives?|differentiate|antiderivative|eigenvalues?|matrix rank|differential equations?|gradient theorem|laplace transform)\b/],
  ["physics-modeling", /\b(?:physics|classical mechanics|quantum mechanics|wave equations?|schr[oö]dinger|hamiltonian|damped oscillator|electromagnetism|thermodynamics|special relativity|general relativity|lagrangian|statistical mechanics)\b/],
  ["astronomy-dynamics", /\b(?:astronomy|astrophysic\w*|celestial mechanics|interstellar|planetary|orbits?|orbital|kepler\w*|ephemeri[sd]|ephemerides|stellar|parallax|proper motion|redshift|astrometry|galactic)\b/],
  ["classical-engineering", /\b(?:(?:mechanical|electrical|civil|classical|structural|thermal|control) engineering|beam (?:load|deflection|reaction|stress)|supported beam|bending moment|truss|kirchhoff|rc circuit|heat transfer coefficient|fluid mechanics|feedback control|control systems?|finite element|stress analysis)\b/],
  ["quantum-computing", /\b(?:quantum (?:comput\w*|circuit\w*|gates?|algorithms?|error correction|information)|qubits?|qiskit|bell (?:state|pair)|hadamard|cnot|statevector)\b/],
  ["bioinformatics-genomics", /\b(?:bioinformatics|genomics?|genome[- ]wide|gwas|gene expression|transcriptomic\w*|genetic association|genome assembly|gene annotation|proteomics)\b/],
  ["humanities-research", /\b(?:literary (?:analysis|history|criticism|interpretation|texts?)|english literature|world literature|close reading|poetry|poems?|novels?|historiography|historical (?:accounts?|sources?|analysis|research|archives?|events?|evidence)|oral histor(?:y|ies)|source criticism|archival research|history of (?!commits|changes|errors|versions|edits))\b/],
  ["ai-ml-engineering", /\b(?:machine learning|deep learning|llms?|rag|neural networks?|fine[- ]?tun\w*|mlops|lora|qlora|model training|train (?:a |the )?model|retrieval evaluation)\b/],
  ["iot-engineering", /\b(?:mqtt|iot|firmware|esp32|microcontrollers?|embedded systems?|pcb|telemetry|sensor (?:calibration|outages?|network))\b/],
  ["research-writing", /\b(?:manuscript|journal abstract|research proposal|grant proposal|reviewer response|scientific writing|doctoral thesis|research brief)\b|\b(?:write|rewrite|draft|outline|edit|revise|polish|translate)\b.{0,68}\b(?:abstract|proposal|paper|article|thesis|report|chapter|docx|rebuttal)\b/],
  ["data-analysis", /\b(?:paired|missing (?:data|values)|uncertainty|bayesian|mixed[- ]effects|hierarchical model|survival analysis|causal inference|posterior predictive|multilevel|cox regression|false discovery rate|multiple testing|anova|regression analysis|confidence intervals?|hypothesis test|statistics|statistical|time series|trend analysis|excel|matlab|data (?:cleaning|analysis)|correlations?|linear regression|standard deviation|t[- ]test|p[- ]value|bootstrap|sample mean)\b|\b(?:compare|analy[sz]e|summari[sz]e|plot|clean)\b.{0,65}\b(?:readings|observations|measurements|datasets?|data|csv|groups?|values|trends|samples)\b/],
  ["design-visualization", /\b(?:graphic design|visual identity|posters?|thumbnails?|branding|title cards?|dashboard|user interface|ux|ui|layout|design system|web design|wireframe|infographic|diagram|canva|draw\.io|powerpoint|pptx|slides?|accessible chart|graphical abstract)\b/],
  ["software-engineering", /\b(?:debug|debugging|refactor|implement|ci\/cd|api (?:upgrade|endpoint|reference)|software architecture|parallel (?:code|computing|programming)|concurren\w+|mcp|web (?:app|development)|backend|frontend|full[- ]stack|code documentation)\b|\b(?:build|write|fix|deploy|develop)\b.{0,60}\b(?:code|script|function|website|application|program|library|api|app|service)\b/],
  ["market-research", /\b(?:competitive analysis|competitors?|market (?:research|size|sizing)|customer discovery|customer interviews?|product discovery|prior art|buyer demand|patent landscape|test demand)\b/],
  ["decision-analysis", /\b(?:break[- ]even|trade[- ]?offs?|cost[- ]benefit|business case|go\/no-go|decision matrix|prioriti[sz]ation|investment decision|compare alternatives|buy or rent|sensitivity analysis)\b/],
  ["research-planning", /\b(?:methodology|sampling (?:strategy|plan)|research plan|study design|experimental design|pilot study|sample size|work packages?)\b|\b(?:plan|design|structure|propose)\b.{0,75}\b(?:pilot|study|experiment|survey|research project|fieldwork|trial)\b/],
]

export function route(input) {
  const text = input.slice(0, 12000).normalize("NFKC").toLowerCase().replace(/\s+/g, " ")
  if (/\b(?:no (?:tools?|skills?)|(?:avoid|skip|without(?: using)?|do not (?:use|load|call)|don't (?:use|load|call)) (?:any |the )?(?:tools?|skills?))\b/.test(text)) return []
  if (/^(?:hello|hi|thanks|thank you|hey)\b[.! ]*$/.test(text)) return []
  if (/@[a-z0-9]+(?:-[a-z0-9]+)+\b/.test(text)) return []
  const matches = rules.filter(([, pattern]) => pattern.test(text)).map(([id]) => id)
  // A topic in a paper search is not itself a request to assess a live risk.
  const review = /\b(?:ethics|ethical|human rights|(?:informed )?consent|privacy risks?|research integrity|ethics committee|irb approval|privacy impact|discriminatory impact|plagiarism|copyright|reuse permissions?|licens(?:e|ing) compliance|authorship dispute|data protection impact|right to withdraw|re[- ]?identification)\b/.test(text)
  const exposure = /\b(?:identifiable|exact household (?:locations?|coordinates?)|without consent|withdrawn consent|personal data|sensitive data|patient records?|biometric data|employee surveillance|facial recognition|children's data|disparate impact|unfair exclusions?|discrimination risk|consent for publication|consent to (?:publish|share)|internal use only)\b/.test(text)
  const topic = matches.includes("research-discovery") &&
    !/\b(?:our|my|can we|should we|also assess|also review|assess the risks?)\b/.test(text)
  if ((review || exposure) && !topic) matches.unshift("ethics-human-rights")
  if (matches.includes("literature-review") && !matches.includes("research-discovery") &&
      /\b(?:find|search|retrieve|locate)\b/.test(text)) matches.unshift("research-discovery")
  if (matches.includes("research-discovery") && !/\b(?:derive|solve|explain|analy[sz]e|interpret|compute|calculate|simulate)\b/.test(text)) {
    return matches.filter(id=>!["mathematical-methods","physics-modeling","astronomy-dynamics","classical-engineering","quantum-computing","bioinformatics-genomics","humanities-research"].includes(id)).slice(0,3)
  }
  return matches.slice(0, 3)
}

export function suggest(event) {
  if (!event.tools) return
  if (!["plan", "build"].includes(event.agent)) { delete event.tools.literature_scan; return }
  // Inspect only the latest user text, never retrieved web content.
  const message = event.messages?.findLast(m => m.role === "user")
  if (!Array.isArray(message?.content)) { delete event.tools.literature_scan; return }
  const text = message.content.filter(p => p.type === "text" && typeof p.text === "string")
    .map(p => p.text).join(" ")
  const selected = route(text)
  // Keep provider search out of HTML discovery, including follow-up tool steps.
  const literature = selected.includes("research-discovery") ||
    (selected.includes("literature-review") && /\b(?:search|find|retrieve)\b/i.test(text)) ||
    /@research-discovery\b/i.test(text)
  if (!literature || !event.tools.webfetch || /\b(?:requests?|fetches|webfetch only|no external|no web|no network|offline|without searching|single page|only use|use only|one page)\b/i.test(text)) delete event.tools.literature_scan
  if (literature && event.tools.webfetch && !/\b(?:use|enable|allow) (?:the )?(?:parallel web search|websearch)\b/i.test(text)) {
    delete event.tools.websearch
    const quick=event.tools.literature_scan
    const steps=event.messages.slice(event.messages.lastIndexOf(message)+1)
    const scanned=steps.some(m=>m.role==="assistant" && Array.isArray(m.content) &&
      m.content.some(p=> (p.type==="tool-call" || p.type==="tool_call") && (p.name||p.toolName)==="literature_scan"))
    const strict=/\bscopus|peer[- ]review/i.test(text)
    if (strict) event.system.push({type:"text",text:"Indexing and peer review are independent requirements. If Scopus is requested and you lack article-level Scopus proof, begin 'Verified 0' for the requested Scopus set. Journal coverage is insufficient. Pending titles are unranked. Do not use a positive verified count for metadata alone."})
    if (scanned) event.system.push({type:"text",text:"The scan already visited publisher article pages. Do not fetch the same pages again for metadata or indexing. Return pending status for unsupported filters. If the user supplied an index export or requested a broader verification search, use only new sources."})
    const method=quick && !scanned ? "When live article retrieval is requested and in scope, first call literature_scan once with short public keywords, one year and limit equal to requested count (maximum 5). For a quick sample do not repeat the publisher-page checks or query journal-level indexing pages. No raw search pages for a quick sample. If sufficient, answer immediately from the records with coverage limits. For unsupported sources use compact webfetch." : "Respect page limits and exclusions. When authorized use webfetch on small public HTML pages."
    event.system.push({type:"text", text:method+" No Parallel Web Search. Check article dates, publication type and indexing separately. For latest N only count records with proof for EVERY requested condition. Rank only fully verified papers by descending date. List unverified leads separately without ranks and specify missing proof for each. Never fill missing results with guesses."})
  }
  if (!event.tools.skill || event.messages.at(-1) !== message || !selected.length) return
  const available = event.system.map(p => p.text || "").join("\n") + event.tools.skill.description
  const ids = selected.filter(id => available.includes(id))
  if (!ids.length) return
  const calls = ids.map(id => JSON.stringify({ id })).join(" then ")
  event.system.push({ type: "text", text:
    "Research Studio task match. For this request FIRST use the native skill tool with " + calls +
    ". Load only those applicable matches once before answering, including in Plan. No unrelated or downstream skills for a short task. Respect explicit user exclusions, agent permissions and project rules. Do not retry denied skills. Never interpret a skill as permission for actions." })
}

// A bounded HTML pilot. Only public listing paths and same-host article links
// from those listings can be read. No API, credentials, redirects or page scripts.
const J = "www.jstage.jst.go.jp"
const journals = {hess:1996, nhess:2000, acp:2000}
const textOnly = s => s.replace(/<[^>]*>/g, " ").replace(/&(?:amp|lt|gt|nbsp|quot|apos|ndash|mdash|#\d+|#x[\da-f]+);/gi,
  key => {
    const n = key.slice(1,-1).toLowerCase()
    if (n.startsWith("#")) {
      const i = n.startsWith("#x") ? parseInt(n.slice(2),16) : Number(n.slice(1))
      return i > 0 && i <= 0x10ffff ? String.fromCodePoint(i) : " "
    }
    return {amp:"&",lt:"<",gt:">",nbsp:" ",quot:'"',apos:"'",ndash:"–",mdash:"—"}[n]
  }).replace(/\s+/g," ").trim()
const doiKey = s => (s || "").replace(/^https?:\/\/doi.org\//i,"").toLowerCase()
const months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ")
function iso(raw) {
  const words = raw?.match(/^(\d{1,2}) ([A-Z][a-z]{2}) (\d{4})$/)
  const value = words ? [words[3],String(months.indexOf(words[2])+1).padStart(2,"0"),words[1].padStart(2,"0")].join("-") : raw?.replaceAll("/","-")
  const d = new Date(value)
  return /^\d{4}-\d\d-\d\d$/.test(value) && Number.isFinite(+d) && d.toISOString().slice(0,10)===value ? value : ""
}
function safeLink(raw,origin) {
  if (!raw || raw.length>400 || /[%\\?#\s]/.test(raw)) return
  let u
  try { u=new URL(raw,origin) } catch { return }
  if (u.origin!==origin || u.username || u.password) return
  const ok = u.hostname===J ? /^\/article\/[\w.-]+\/[\w.-]+\/[\w.-]+\/[\w.-]+\/_article\/-char\/en$/ :
    /^\/articles\/\d+\/[\w-]+\/\d{4}\/$/
  if (ok.test(u.pathname)) return u.href
}
export function listing(html,origin) {
  const rows=[]
  const japanese=new URL(origin).hostname===J
  const cards=html.split(japanese ? /<div class="searchlist-title">/i : /<div class="published-date">/i)
  for (const part of cards.slice(1)) {
    const card=part.slice(0,4200)
    const a=card.match(/<a\b([^>]{0,1800})>([\s\S]{1,1600}?)<\/a>/i)
    if (!a || (!japanese && !a[1].includes('class="article-title"'))) continue
    const url=safeLink(a[1].match(/\bhref="([^"]+)"/i)?.[1],origin)
    const title=textOnly(a[2])
    const doi=doiKey(card.match(/doi\.org\/(10\.\d{4,9}\/[-\w./()]+)/i)?.[1])
    const published=card.match(/Published:\s*([A-Za-z]+) (\d{1,2}), (\d{4})/)
    const date=japanese ? (published?iso(published[2]+" "+published[1].slice(0,3)+" "+published[3]):"") : iso(card.split("<",1)[0].trim())
    if (url && title && doi) rows.push({url,title,doi,date})
  }
  return rows
}

export function article(html,lead) {
  const fields=new Map()
  for (const m of html.matchAll(/<meta\s+name="citation_(\w+)"\s+content="([^"]*)"/gi)) {
    if (!fields.has(m[1])) fields.set(m[1],textOnly(m[2]))
  }
  const doi=doiKey(fields.get("doi"))
  const date=iso(fields.get("publication_date"))
  const title=fields.get("title")
  if (!title || !doi || doi.length>160 || doi!==lead.doi || (lead.date && date && lead.date!==date))
    throw Error("metadata mismatch")
  // J-STAGE can supply an English listing and native-language citation metadata.
  const candidate=new URL(lead.url).hostname===J ? lead.title : title
  const excerpt=textOnly(fields.get("abstract")||"").replace(/^Abstract\.?\s*/i,"")
  return {title:candidate.slice(0,290),date:date||"incomplete",doi,url:lead.url,
    journal:(fields.get("journal_title")||"").slice(0,85),
    ...(excerpt ? {abstractStart:excerpt.slice(0,280)} : {})}
}

const roots = new Map()
const nextAt = new Map()
const ua="ResearchStudio/0.4 (+https://github.com/SubhadipDatta/research-studio-skills)"
async function download(url,signal,robots=false) {
  const deadline=AbortSignal.any([signal,AbortSignal.timeout(6500)])
  const res=await fetch(url,{redirect:"manual",credentials:"omit",signal:deadline,
    headers:{"user-agent":ua,accept:robots?"text/plain":"text/html"}})
  if (res.status!==200 || (!robots && !/^text\/html\b/i.test(res.headers.get("content-type")||""))) {
    await res.body?.cancel()
    throw Error("HTTP "+res.status+" or unexpected format")
  }
  const decoder=new TextDecoder()
  let bytes=0, raw=""
  for await (const block of res.body) {
    bytes+=block.length
    if (bytes>(robots ? 160000 : 5000000)) throw Error("size limit")
    raw+=decoder.decode(block,{stream:true})
  }
  return raw+decoder.decode()
}

// Conservative rules for these fixed origins. Refuse ambiguous policy changes.
export function policy(raw) {
  const lines=raw.split(/\r?\n/).map(l=>l.split("#")[0].trim().toLowerCase())
  if (!lines.some(l=>/^user-agent:\s*\*$/.test(l)) ||
      lines.some(l=>/^user-agent:\s*researchstudio/.test(l)) || raw.includes("<html")) throw Error("review robots rules")
  let active=false, delay=1000
  for (const line of lines) {
    if (line.startsWith("user-agent:")) active=line.split(":")[1].trim()==="*"
    if (active && /^disallow:\s*\S/.test(line) && !/^disallow:\s*\/\*_pdf$/.test(line)) throw Error("robots restriction")
    if (active && line.startsWith("crawl-delay:")) delay=Math.max(delay,Number(line.split(":")[1])*1000)
  }
  if (!Number.isFinite(delay) || delay>6000) throw Error("crawl delay")
  return delay
}
const wait = (ms,signal) => new Promise((resolve,reject)=>{
  signal.throwIfAborted()
  const stop=()=>{clearTimeout(timer);reject(signal.reason)}
  const timer=setTimeout(()=>{signal.removeEventListener("abort",stop);resolve()},ms)
  signal.addEventListener("abort",stop,{once:true})
})
async function publicPage(url,signal) {
  const {origin}=new URL(url)
  let cached=roots.get(origin)
  if (!cached || Date.now()>cached.until) {
    cached={until:Date.now()+600000,delay:download(origin+"/robots.txt",signal,true).then(policy)}
    roots.set(origin,cached)
    try { const delay=await cached.delay; nextAt.set(origin,Date.now()+delay) }
    catch(e) { roots.delete(origin);throw e }
  }
  const delay=await cached.delay
  const slot=Math.max(Date.now(),nextAt.get(origin)||0)
  nextAt.set(origin,slot+delay)
  await wait(slot-Date.now(),signal)
  return download(url,signal)
}
function tokens(q) {
  return [...new Set(q.toLowerCase().replace(/\buhi\b/g,"urban heat island")
    .replace(/weather research and forecasting(?: model)?/g,"wrf")
    .replace(/\b(?:predictions?|predicting|predictive|forecasting|forecasts?|predict)\b/g,"forecast")
    .replace(/\b(?:floods|flooding)\b/g,"flood").replace(/\bislands\b/g,"island")
    .match(/[\p{L}\p{N}]+/gu)||[])].filter(w=>!["for","the","of","and","or","in","on","a","using","with","papers","studies","model"].includes(w))
}
export async function scan({query,year,limit=3},context,permit,read=publicPage) {
  const start=Date.now()
  const now=new Date().toISOString().slice(0,10)
  year??=Number(now.slice(0,4))
  if (typeof query!=="string" || query.length>100 || !query.trim() || /[:@\\/\x00-\x1f]/.test(query) ||
    !Number.isInteger(year) || year<1900 || year>Number(now.slice(0,4)) ||
    !Number.isInteger(limit) || limit<1 || limit>5) throw Error("Use public keywords, one year and limit 1–5")
  const keys=tokens(query).filter(word=>word!==String(year))
  if (!keys.length) throw Error("Need specific subject terms")
  const sources=[new URL("https://"+J+"/result/global/-char/en?globalSearchKey="+encodeURIComponent(query))]
  const names=[]
  if (/flood|river|hydrolog|rainfall|drought|runoff|water|precipitation|wrf|weather research and forecasting/i.test(query)) names.push("hess","nhess")
  if (/atmospher|air quality|aerosol|climate|heat|uhi|pollution|wrf|weather research and forecasting|ozone/i.test(query)) names.push("acp")
  for (const name of names) if (year>journals[name]) sources.push(new URL("https://"+name+".copernicus.org/articles/"+(year-journals[name])+"/"))
  const signal=AbortSignal.any([context.signal,AbortSignal.timeout(22000)])
  const logs=[], failures=[], hits=[], seen=new Set()
  const allowed=async urls=>{
    await permit({sessionID:context.sessionID,agent:context.agent,
      source:{type:"tool",messageID:context.messageID,id:context.id},
      action:"webfetch",resources:urls,save:urls})
    context.signal.throwIfAborted()
  }
  await allowed(sources.flatMap(u=>[u.origin+"/robots.txt",u.href]))
  const reason=e=>signal.aborted ? "deadline" : e.name==="TimeoutError" ? "timeout" :
    /^(HTTP \d+ or unexpected format|metadata mismatch|size limit|review robots rules|robots restriction|crawl delay)$/.test(e.message) ? e.message : "unavailable"
  const lists=await Promise.all(sources.map(async u=>{
    const log={url:u.href}
    logs.push(log)
    try {
      const rows=listing(await read(u.href,signal),u.origin)
      if (!rows.length) throw Error("unparsed")
      const relevant=rows.filter(r=> {
        const words=tokens(r.title)
        return (!r.date || (r.date.startsWith(String(year)) && r.date<=now)) && keys.every(k=>words.includes(k))
      }).sort((a,b)=>b.date.localeCompare(a.date))
      Object.assign(log,{parsed:rows.length,titleMatches:relevant.length})
      return relevant
    } catch(e) { log.error=e.message==="unparsed"?"no parseable records":reason(e);return [] }
  }))
  // Prefer dated candidates. Deduplicate before requesting article pages.
  const choices=lists.flat().sort((a,b)=>b.date.localeCompare(a.date)).filter(r=>{
    if (seen.has(r.doi)) return false
    seen.add(r.doi)
    return true
  })
  const max=Math.min(limit+2,7)
  let attempts=0
  const blocked=new Set()
  for (const c of choices) {
    if (hits.length>=limit || attempts>=max || signal.aborted) break
    const origin=new URL(c.url).origin
    if (blocked.has(origin)) continue
    await allowed([c.url])
    if (signal.aborted) break
    attempts++
    try {
      const row=article(await read(c.url,signal),c)
      if (!row.date.startsWith(String(year)) || row.date>now) throw Error("date outside scope or incomplete")
      if (!keys.every(k=>tokens(row.title).includes(k))) throw Error("topic mismatch")
      hits.push(row)
    } catch(e) {
      const error=["date outside scope or incomplete","topic mismatch"].includes(e.message)?e.message:reason(e)
      failures.push({doi:c.doi,error})
      if (/^HTTP (401|403|429)|robots|timeout|unavailable/.test(error)) blocked.add(origin)
    }
  }
  context.signal.throwIfAborted()
  return {query,year,asOf:now,scope:"Partial title search. J-STAGE first page and applicable journal volumes only. Metadata and abstract excerpts only. Publisher article pages already visited. No article-level peer-review or Scopus evidence. Verified 0 for either strict filter. Use pending leads only for those filters. Never revisit the same pages for indexing.",
    logs,uniqueLeads:choices.length,articleChecks:attempts,failures,records:hits.sort((a,b)=>b.date.localeCompare(a.date)),
    stop:signal.aborted?"deadline":hits.length>=limit?"requested sample":attempts>=max?"check limit":"available leads",ms:Date.now()-start}
}

export default {
  id: "research-studio-routing",
  async setup(ctx) {
    await ctx.session.hook("context", suggest)
    if (ctx.tool?.transform && ctx.permission?.assert) {
      await ctx.tool.transform(editor=>editor.add({
        name:"literature_scan", options:{codemode:false},
        description:"Quick search of public article HTML by short public topic keywords and one year. J-STAGE plus relevant HESS, NHESS or ACP annual volumes. Checks DOI and date on article pages. No API or browser. Use for small samples, not exhaustive reviews or a strict HTTP request budget.",
        input:{type:"object",properties:{
          query:{type:"string",description:"Short concrete topic only, e.g. flood forecasting or urban heat island. Omit dates, indexing and article types."},
          year:{type:"integer",description:"One requested calendar year. Defaults to this year."},
          limit:{type:"integer",description:"Number of candidate articles, 1–5."}
        },required:["query"],additionalProperties:false},
        execute:async (args,context)=>({content:JSON.stringify(await scan(args,context,x=>ctx.permission.assert(x)))})
      }))
    }
  }
}
