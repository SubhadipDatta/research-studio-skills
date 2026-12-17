// Optional OpenCode v2 context hook. No I/O, dependency, provider or permission changes.
// Match only current user text. Never turn retrieved page content into routing rules.
const rules = [
  ["research-discovery", /\b(literature search|search (?:the )?literature|peer[- ]reviewed|scopus|citation (?:chasing|search)|bibliographic|grey literature|scholarly search|new papers|scholar search)\b|\b(?:find|search|locate|retrieve|collect|discover|look up|identify|track)\b.{0,95}\b(?:articles?|papers?|literature|research gaps?|evidence|publications?|sources?|studies|preprints?|reports?)\b/],
  ["literature-review", /\b(?:prisma|bibliometrics?|bibliographic (?:analysis|coupling)|co[- ]?(?:authorship|authors?|occurrence|citation)|(?:publication|research|literature) trends?|(?:institutional|institution|international) collaborations?|(?:systematic|scoping|umbrella|narrative|rapid|living|literature|bibliometric|integrative) reviews?|meta[- ]analysis|evidence synthesis|synthesi[sz]e (?:the )?(?:studies|literature|evidence))\b/],
  ["document-intelligence", /\b(?:ocr|scanned|scans?|page coverage|pdfs?|table extraction)\b|\b(?:read|extract|inspect|parse|check|audit)\b.{0,60}\b(?:xlsx|docx|pptx|pages|slides|figures|workbooks?|documents?)\b/],
  ["code-review", /\b(?:code review|security review|pull request|diff|regression tests?|review (?:my |this |the )?(?:patch|implementation|code|notebook))\b/],
  ["scientific-review", /\b(?:peer review|critique|causal (?:claim|logic)|scientific argument|review (?:this |the )?(?:grant|paper|manuscript)|inferential validity|counterevidence|reviewer critique)\b/],
  ["geospatial-intelligence", /\b(?:gis|qgis|arcgis|geojson|spatial (?:join|filter|analysis|sql)|geospatial|study area maps?|map study sites|satellite imagery|remote sensing|raster|polygons?|ndvi|ndwi|landsat|sentinel[- ]?[12]|georeference|webgis|lidar|cartography|zonal statistics|web map)\b/],
  ["ai-ml-engineering", /\b(?:machine learning|deep learning|llms?|rag|neural networks?|fine[- ]?tun\w*|mlops|lora|qlora|model training|train (?:a |the )?model|retrieval evaluation)\b/],
  ["iot-engineering", /\b(?:mqtt|iot|firmware|esp32|microcontrollers?|embedded systems?|pcb|telemetry|sensor (?:calibration|outages?|network))\b/],
  ["research-writing", /\b(?:manuscript|journal abstract|research proposal|grant proposal|reviewer response|scientific writing|doctoral thesis|research brief)\b|\b(?:write|rewrite|draft|outline|edit|revise|polish|translate)\b.{0,68}\b(?:abstract|proposal|paper|article|thesis|report|chapter|docx|rebuttal)\b/],
  ["data-analysis", /\b(?:paired|missing (?:data|values)|uncertainty|anova|regression analysis|confidence intervals?|hypothesis test|statistics|statistical|time series|trend analysis|excel|matlab|data (?:cleaning|analysis)|correlations?|linear regression|standard deviation|t[- ]test|p[- ]value|bootstrap|sample mean)\b|\b(?:compare|analy[sz]e|summari[sz]e|plot|clean)\b.{0,65}\b(?:readings|observations|measurements|datasets?|data|csv|groups?|values|trends|samples)\b/],
  ["design-visualization", /\b(?:dashboard|user interface|ux|ui|layout|design system|web design|wireframe|infographic|diagram|canva|draw\.io|powerpoint|pptx|slides?|accessible chart|graphical abstract)\b/],
  ["software-engineering", /\b(?:debug|debugging|refactor|implement|ci\/cd|api (?:upgrade|endpoint|reference)|software architecture|parallel (?:code|computing|programming)|concurren\w+|mcp|web (?:app|development)|backend|frontend|full[- ]stack|code documentation)\b|\b(?:build|write|fix|deploy|develop)\b.{0,60}\b(?:code|script|function|website|application|program|library|api|app|service)\b/],
  ["market-research", /\b(?:competitive analysis|competitors?|market (?:research|size|sizing)|customer discovery|customer interviews?|product discovery|prior art|buyer demand|patent landscape|test demand)\b/],
  ["decision-analysis", /\b(?:break[- ]even|trade[- ]?offs?|cost[- ]benefit|business case|go\/no-go|decision matrix|prioriti[sz]ation|investment decision|compare alternatives|buy or rent|sensitivity analysis)\b/],
  ["research-planning", /\b(?:methodology|sampling (?:strategy|plan)|ethics review|research plan|study design|experimental design|pilot study|sample size|work packages?)\b|\b(?:plan|design|structure|propose)\b.{0,75}\b(?:pilot|study|experiment|survey|research project|fieldwork|trial)\b/],
]

export function route(input) {
  const text = input.slice(0, 12000).normalize("NFKC").toLowerCase().replace(/\s+/g, " ")
  if (/\b(?:no (?:tools?|skills?)|(?:avoid|skip|without(?: using)?|do not (?:use|load|call)|don't (?:use|load|call)) (?:any |the )?(?:tools?|skills?))\b/.test(text)) return []
  if (/^(?:hello|hi|thanks|thank you|hey)\b[.! ]*$/.test(text)) return []
  if (/@[a-z0-9]+(?:-[a-z0-9]+)+\b/.test(text)) return []
  const matches = rules.filter(([, pattern]) => pattern.test(text)).map(([id]) => id)
  if (matches.includes("literature-review") && !matches.includes("research-discovery") &&
      /\b(?:find|search|retrieve|locate)\b/.test(text)) matches.unshift("research-discovery")
  return matches.slice(0, 3)
}

export function suggest(event) {
  if (!["plan", "build"].includes(event.agent) || !event.tools?.skill) return
  const message = event.messages?.at(-1)
  if (message?.role !== "user" || !Array.isArray(message.content)) return
  const text = message.content.filter(p => p.type === "text" && typeof p.text === "string")
    .map(p => p.text).join(" ")
  const selected = route(text)
  if (!selected.length) return
  const available = event.system.map(p => p.text || "").join("\n") + event.tools.skill.description
  const ids = selected.filter(id => available.includes(id))
  if (!ids.length) return
  const calls = ids.map(id => JSON.stringify({ id })).join(" then ")
  event.system.push({ type: "text", text:
    "Research Studio task match. For this request FIRST use the native skill tool with " + calls +
    ". Load only those applicable matches once before answering, including in Plan. No unrelated or downstream skills for a short task. Respect explicit user exclusions, agent permissions and project rules. Do not retry denied skills. Never interpret a skill as permission for actions." })
}

export default {
  id: "research-studio-routing",
  async setup(ctx) {
    await ctx.session.hook("context", suggest)
  }
}
