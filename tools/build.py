"""Builds the static pages from the bodies below. Run: python3 tools/build.py"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://minushalf.com"
MAIL = "hello@emrebayram.app"

def page(path, title, desc, body):
    home = "../" * (len(path.split("/")) if path else 0) or "./"
    url = f"{SITE}/{path + '/' if path else ''}"
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Minus Half">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{home}styles.css">
<link rel="icon" href="{home}assets/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{home}assets/apple-touch-icon.png">
</head>
<body>
<header><div class="wrap"><a class="logo" href="{home}"><img src="{home}assets/mark.svg" alt="" width="32" height="32">Minus Half</a>
<nav><a href="{home}tars/">TARS</a><a href="{home}#products">Products</a><a href="{home}#roadmap">Roadmap</a><a href="{home}#company">Company</a></nav></div></header>
<main>
{body.strip()}
</main>
<footer><div class="wrap">
<p><b>Minus Half</b> · AI software products · Ankara, Türkiye</p>
<p><a href="mailto:{MAIL}">{MAIL}</a> <a href="{GH}">GitHub</a> <a href="https://www.linkedin.com/in/emre-bayram-4a169932/">LinkedIn</a></p>
<p class="small">© 2026 Emre Bayram</p>
</div></footer>
</body>
</html>
"""
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)

GH = "https://github.com/emrebayramc/tars"
DOCS = GH + "/blob/main/docs"

STACK = f"""<figure class="stack">
<div class="layer"><p class="layer-name">Interfaces</p><div class="cells"><span>Desktop app</span><span>Terminal</span><span>Slack</span><span>HTTP API</span></div></div>
<div class="layer core"><p class="layer-name">Agent runtime</p><div class="cells"><span><b>Turn loop</b>Model, tools, evidence, repeat</span><span><b>Objective Tree</b>Goals, criteria and limits as typed records</span><span><b>Execution policy</b>Checks each tool call before it runs</span><span><b>Journal</b>Recovers work after a crash or restart</span></div></div>
<div class="layer split"><div><p class="layer-name">Models</p><div class="cells"><span>OpenAI</span><span>Azure OpenAI</span><span>QwenCloud</span><span>Anthropic*</span><span>Local*</span></div></div>
<div><p class="layer-name">Tools</p><div class="cells"><span>Files</span><span>Shell</span><span>Git and GitHub</span><span>MCP servers</span><span>Web search</span></div></div></div>
<figcaption>How TARS is put together. The runtime is Python and FastAPI; clients follow it over HTTP and server-sent events. * Experimental.</figcaption>
</figure>"""

page("", "Minus Half · AI software that keeps track of long work",
 "Minus Half builds AI software: TARS, an open-source coding agent for macOS, Windows and Linux, AI APIs for developers, and Lora, a family organizer.", f"""
<section class="hero"><div class="wrap">
<h1>AI software that keeps track of long work.</h1>
<p class="lede">Minus Half builds TARS, an open-source coding agent that keeps the goal, the evidence and your approvals on record. AI APIs for developers are next.</p>
<p class="actions"><a class="button" href="{GH}/releases/latest">Download TARS</a> <a class="button ghost" href="tars/">How TARS works</a></p>
<ul class="facts"><li><b>macOS, Windows, Linux</b>Desktop builds with the backend included</li><li><b>Your model, your key</b>OpenAI, Azure OpenAI, QwenCloud and more</li><li><b>MIT license</b>The whole TARS codebase is public</li></ul>
</div></section>

<section><div class="wrap">
<h2 id="products">Products and business model</h2>
<p class="intro">Minus Half develops and runs its own products. Planned revenue is subscriptions for hosted TARS and Lora, and paid access to the APIs.</p>
<div class="products">
<div class="product lead">
<h3><img class="mark" src="assets/tars-mark.webp" alt="" width="32" height="32"> TARS</h3>
<p>AI coding agent for software developers and teams. It reads the code, edits files, runs commands and opens pull requests in your own repository.</p>
<dl><dt>Stage</dt><dd>Public since December 2026. Experimental, with frequent releases.</dd><dt>Price</dt><dd>Free and open source. You pay your model provider directly.</dd><dt>Planned</dt><dd>A paid hosted version, with no server or setup of your own. The open-source version stays free.</dd></dl>
<p><a href="tars/">About TARS →</a></p>
</div>
<div class="product">
<h3>AI APIs</h3>
<p>AI features that developers can call from their own software.</p>
<dl><dt>Stage</dt><dd>Planned. Documentation and pricing will be published with the first API.</dd></dl>
</div>
<div class="product">
<h3><img src="assets/lora-mark.svg" alt="" width="32" height="32"> Lora</h3>
<p>Family calendar, lists and meal plan with a voice assistant, for Android and iPhone.</p>
<dl><dt>Stage</dt><dd>Private testing. Google Play and App Store release to follow.</dd><dt>Price</dt><dd>Free plan, or Lora Family at $4.99 a month or $39.99 a year from launch.</dd></dl>
<p><a href="https://emrebayram.app/lora/">About Lora →</a></p>
</div>
</div>
</div></section>

<section><div class="wrap">
<h2>The engineering behind TARS</h2>
<p class="intro">Most of the work in a coding agent is outside the model: remembering what was asked, knowing what already ran, and stopping when it should. TARS has its own runtime for that.</p>
{STACK}
<div class="grid">
<div><h3>Goals are data, not chat history</h3><p>The Objective Tree stores each goal, its acceptance criteria and your restrictions as typed, versioned records. A long conversation can be compacted without losing what you asked for.</p></div>
<div><h3>Work survives a restart</h3><p>Turns and tool results are journaled. After a crash, TARS resumes the turns it can and checks any command whose outcome is unknown before running it again.</p></div>
<div><h3>Tool calls pass a policy check</h3><p>Commands can wait for your approval, and TARS asks before editing files outside the project. Operators can set an allowlist or deny execution entirely.</p></div>
<div><h3>Models are replaceable</h3><p>Every provider sits behind one interface, so the agent loop stays the same when you switch models. Token use is recorded for each call.</p></div>
</div>
<p><a href="tars/">Read the technical overview of TARS →</a></p>
</div></section>

<section><div class="wrap">
<h2 id="roadmap">Roadmap</h2>
<ul class="roadmap">
<li><b>TARS</b><span>Publish which features each model provider supports, and test Anthropic models live in CI.</span></li>
<li><b>TARS</b><span>Benchmark local models on latency, tool-call accuracy and cost, then recommend the ones that finish real coding tasks.</span></li>
<li><b>TARS</b><span>Offer a paid hosted version alongside the open-source one.</span></li>
<li><b>AI APIs</b><span>Release the first API with public documentation and pricing.</span></li>
<li><b>Lora</b><span>Release on Google Play and the App Store, and start subscriptions.</span></li>
</ul>
<p class="meta">Details for TARS are in the <a href="{DOCS}/ROADMAP.md">public roadmap</a>.</p>
</div></section>

<section><div class="wrap">
<h2 id="company">Company</h2>
<div class="bio"><img src="assets/emre.webp" width="160" height="160" alt="Emre Bayram"><div><h3>Emre Bayram, founder</h3><p>Emre designs, builds and runs Minus Half's products from Ankara, Türkiye. He has written software since 2004, starting with defense systems at Aselsan and Havelsan, where he led a team of ten on mission-planning software. He was a tech lead at Facebook in London from 2017 to 2020, on Ads and Audience Network, then a Distinguished Engineer in the Toptal network and Head of Engineering Europe at Trust Lab. He is also CTO and AI architect at AppNava.</p>
<p>Contact: <a href="mailto:{MAIL}">{MAIL}</a></p></div></div>
</div></section>
""")

SKILLS = [
 ("Code and pull requests", [
  ("github_pr_creation", "Open a GitHub pull request."),
  ("pr_review", "Review a pull request for defects, without changing it."),
  ("pr_review_fix", "Fix review comments, then push to the same pull request."),
  ("merge_conflict_resolution", "Resolve git merge conflicts."),
  ("large_file_refactoring", "Split an oversized file into modules."),
  ("reference_implementation_reuse", "Adapt code that already works before writing a second version."),
  ("test_speed", "Speed up or trim a slow test suite."),
  ("mobile_app_validation", "Check a mobile app's screens on a real device or emulator."),
 ]),
 ("Finding out what happened", [
  ("evidence_driven_investigation", "Trace a failure using logs and data from the running system, not code alone."),
  ("structured_artifact_inspection", "Pull answers out of large JSON and data files without reading all of it."),
  ("external_tool_access", "Get data from other services through an API, MCP, a command-line tool or a browser."),
  ("slack_read", "Search Slack and read threads."),
  ("tars_session_debug", "Work out what TARS itself did in an earlier session."),
 ]),
 ("Documents and media", [
  ("document_delivery", "Write a document or decision table, with the evidence kept separate."),
  ("brand_marketing", "Plan and make logos, brand kits and ads."),
  ("image_generation", "Generate and adapt images."),
  ("video_production", "Make short videos from screenshots, recordings and narration."),
 ]),
 ("Longer and parallel work", [
  ("objective_workflow", "Keep track of the goal and its steps on complex tasks."),
  ("isolated_coding_worktrees", "Give each parallel coding agent its own branch and folder."),
  ("subagent_profile_configuration", "Set up reusable helper agents for work you delegate often."),
  ("workspace_artifact_lifecycle", "Reuse generated files between turns and clean up temporary ones."),
 ]),
 ("Teaching TARS", [
  ("skill_writing", "Write or repair a skill."),
  ("skill_improvement_review", "Turn a correction you made into a skill for the project."),
 ]),
]

def skills():
    return "\n".join(f'<h3>{group}</h3>\n<ul class="skills">\n' + "\n".join(
        f'<li><a href="{GH}/blob/main/src/tars/skills/{n}.md"><code>{n}</code></a><span>{d}</span></li>' for n, d in items) + "\n</ul>"
        for group, items in SKILLS)

page("tars", "TARS · Open-source AI coding agent",
 "TARS is an open-source AI coding agent with durable goals, crash recovery and execution policy. Desktop app, terminal and Slack, with the model you choose.", f"""
<section class="hero"><div class="wrap">
<p class="kicker"><img class="mark" src="../assets/tars-mark.webp" alt="" width="28" height="28"> TARS · by Minus Half</p>
<h1>An open-source coding agent with a runtime built for long tasks.</h1>
<p class="lede">Give TARS a task and it reads the code, edits files, runs commands and opens pull requests. You choose the AI model, and you can teach it how your team works.</p>
<p class="actions"><a class="button" href="{GH}/releases/latest">Download the desktop app</a> <a class="button ghost" href="{GH}">Source on GitHub</a> <a href="{DOCS}/ARCHITECTURE.md">Architecture document</a></p>
<p class="status"><b>Status, December 2026:</b> public and experimental, with frequent releases for macOS (Apple Silicon), Windows and Linux. Expect rough edges and breaking changes.</p>
</div></section>

<section><div class="wrap">
<h2 id="architecture">Architecture</h2>
<p class="intro">One backend owns sessions, model calls and state. The apps are clients of it, so a dropped connection doesn't end a turn: the app reconnects and follows the same one.</p>
{STACK}
<dl class="specs tech">
<dt>Turn loop</dt><dd>Each step refreshes the goal, calls the model, runs the tools it asks for and feeds the results back. There is no fixed step or time limit on a turn, and no second model hidden behind the one you see.</dd>
<dt>Objective Tree</dt><dd>Goals, steps, acceptance criteria and your restrictions are strict typed records. Every change is validated and committed against an expected revision, so a stale write can't overwrite a newer goal. <a href="{DOCS}/objective-planning-and-completion.md">Planning and completion</a></dd>
<dt>Recovery</dt><dd>Turn status and tool results go to a journal. On startup TARS reconciles unfinished turns and resumes the ones it can. A command that was running when the server stopped is marked “outcome unknown” and checked before it is repeated. <a href="{DOCS}/session_state_internals.md">Session state</a></dd>
<dt>Context</dt><dd>Editing a file invalidates earlier reads of it, so the model doesn't work from an old copy. Long sessions are compacted, while the goal and its limits stay in the Objective Tree.</dd>
<dt>Remote execution</dt><dd>The backend can run on another computer while tools run on yours. Each call is leased to one executor, which stops two clients from doing the same work twice. <a href="{DOCS}/remote-executor-contract.md">Executor contract</a></dd>
<dt>Subagents</dt><dd>Delegated work is named and visible. Coding subagents get their own Git worktree and branch, so parallel changes don't collide.</dd>
<dt>Usage data</dt><dd>Tokens are recorded for each model call, and cost when you set your provider's rates. Telemetry is off; OpenTelemetry export is there if you turn it on.</dd>
</dl>
</div></section>

<section><div class="wrap">
<h2 id="models">Models</h2>
<p class="intro">TARS has no default model and adds no markup. You bring a key, and every provider goes through the same interface.</p>
<div class="table"><table>
<thead><tr><th>Provider</th><th>Support</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>OpenAI and compatible services</td><td>Supported</td><td>Any endpoint that speaks the same API</td></tr>
<tr><td>Azure OpenAI</td><td>Supported</td><td>API key or Microsoft Entra ID</td></tr>
<tr><td>QwenCloud</td><td>Supported</td><td>Responses endpoint</td></tr>
<tr><td>Anthropic</td><td>Experimental</td><td>Tested against recorded API events so far</td></tr>
<tr><td>Local models</td><td>Experimental</td><td>Ollama, LM Studio or vLLM; larger models work better</td></tr>
</tbody></table></div>
</div></section>

<section><div class="wrap">
<h2 id="security">Permissions and security</h2>
<ul class="plain">
<li>The model marks commands that need your consent. Those wait until you approve that exact call.</li>
<li>TARS asks before it changes files outside the open project.</li>
<li>An operator can restrict commands to an allowlist, require approval for each one, or deny them all. The policy is fixed when the server starts, and a workspace can't change it.</li>
<li>Without an access key, the backend answers only requests made to your own machine, and it refuses requests from other websites.</li>
</ul>
<p>These are permission checks, not an operating-system sandbox: TARS runs commands as your user. The details are in <a href="{DOCS}/execution_permissions.md">execution permissions</a>, and vulnerabilities can be <a href="{GH}/blob/main/SECURITY.md">reported privately</a>.</p>
</div></section>

<section><div class="wrap">
<h2>Where you use it</h2>
<dl class="specs tech">
<dt>Desktop app</dt><dd>Sessions by repository, with changes, files, terminals and tasks beside the conversation. The backend is included.</dd>
<dt>Terminal</dt><dd>The same agent from a shell, including one-shot runs for scripts.</dd>
<dt>Slack</dt><dd>Each thread is a lasting TARS session on a repository, with approval buttons in the thread.</dd>
<dt>MCP</dt><dd>Connect other services through MCP servers. The desktop app asks before it runs a repository's servers for the first time.</dd>
</dl>
</div></section>

<section><div class="wrap">
<h2 id="skills">Skills</h2>
<p class="intro">A skill is a short text file with instructions for one kind of job. TARS sees a one-line description of each and opens the full text only when a task calls for it, which keeps the model's context small. {sum(len(items) for _, items in SKILLS)} are built in:</p>
{skills()}
</div></section>

<section><div class="wrap">
<h2>Write your own</h2>
<p>Put a Markdown file in <code>.tars/skills/</code> in your project, or in <code>~/.tars/skills/</code> to use it in every project. For example, <code>.tars/skills/release_notes.md</code>:</p>
<pre><code>---
name: release_notes
description: Write release notes for a new version of this app.
---

# Release notes

1. List the pull requests merged since the last tag.
2. Group them into New, Fixed and Changed.
3. Write one plain sentence for each. Leave out internal work.</code></pre>
<p>You can also ask TARS to write the skill for you.</p>
</div></section>

<section><div class="wrap">
<h2>Get TARS</h2>
<p>The <a href="{GH}/releases/latest">desktop app</a> includes everything except git. On first start it asks for a model provider, your key and a project folder. To run TARS from source or in a terminal, follow the <a href="{GH}#quick-start-from-source">quick start</a>.</p>
<p>TARS is free under the MIT license. A paid hosted version is planned for people who would rather not run the backend themselves. To hear when it opens, write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<p>Report bugs and ask for features in <a href="{GH}/issues">issues</a>, and see the <a href="{DOCS}/ROADMAP.md">roadmap</a> for what comes next.</p>
</div></section>
""")
