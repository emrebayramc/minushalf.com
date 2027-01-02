"""The APIs section and the articles. Called at the end of build.py.

Prices are written once, here. They must match the live prices on Apify.
Samples are real output from January 1, 2027, shortened where the text says so.
"""
import csv, html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE = "https://apify.com/emrebayram/"
APIS = {
    "job-postings": dict(name="Job Postings API", actor="job-postings-api", price="$0.50", unit="1,000 jobs",
        short="Search about 1.5 million open jobs by title and place, or follow companies and get only the jobs that are new, changed or closed."),
    "tech-stack": dict(name="Tech Stack API", actor="tech-stack-tracker", price="$0.25", unit="1,000 websites",
        short="See which tools a list of websites uses, and what each one added or dropped since your last check."),
    "http-requests": dict(name="Bulk HTTP Request API", actor="http-request-runner", price="$0.15", unit="1,000 answers",
        short="Send a list of HTTP requests and get every answer back in one table. Blocked and failed requests are free."),
    "file-downloader": dict(name="Bulk File Downloader API", actor="bulk-file-downloader", price="$0.30", unit="1,000 files",
        short="Save files from a list of links, or collect every PDF, image or spreadsheet linked on a page."),
    "pdf-to-text": dict(name="PDF to Text API", actor="pdf-to-text", price="$0.20", unit="1,000 PDFs",
        short="Turn a list of PDF links into text, page by page if you want it. One price per file, whatever its length."),
}


def pretty(obj):
    """Indented JSON, with short lists and small objects on one line."""
    text = json.dumps(obj, indent=2, ensure_ascii=False)
    short = lambda m: re.sub(r"\s*\n\s*", " ", m[0]).replace("[ ", "[").replace(" ]", "]")
    return re.sub(r"\[[^\[\]{}]*\]|(?<=\n)( +)\{[^{}\[\]]*\}", lambda m: (m[1] or "") + short(m).strip() if len(short(m)) < 110 else m[0], text)


def code(text):
    return f"<pre><code>{html.escape(text.strip(), quote=False)}</code></pre>"


def call(slug, body):
    return code(f"""curl -X POST \\
  "https://api.apify.com/v2/acts/emrebayram~{APIS[slug]['actor']}/run-sync-get-dataset-items" \\
  -H "Authorization: Bearer $APIFY_TOKEN" \\
  -H "Content-Type: application/json" \\
  -d '{pretty(body)}'""")


def sample(obj):
    return code(pretty(obj))


def api_page(page, slug, title, desc, lede, body):
    a = APIS[slug]
    others = "".join(f'<li><a href="../{s}/">{o["name"]}</a></li>' for s, o in APIS.items() if s != slug)
    page(f"apis/{slug}", title, desc, f"""
<p class="kicker"><a href="../">APIs</a></p>
<h1>{a['name']}</h1>
<p class="lede">{lede}</p>
<p class="price">{a['price']} <span>per {a['unit']}</span></p>
<p><a class="button" href="{STORE}{a['actor']}">Open it on Apify</a></p>
{body.strip()}
<h2>How calling it works</h2>
<p>The API runs on Apify, which handles accounts, keys and billing. Create a free Apify account, copy your API token from its settings, and use it in the example above. The address in the example waits up to five minutes and returns the results directly. For longer jobs, start a run and collect the results when it finishes, as described in <a href="https://docs.apify.com/api/v2">Apify's API reference</a>. Apify also adds a start fee of $0.00005 or a little more per run, depending on the memory you choose.</p>
<h2>Other APIs</h2>
<ul class="plain">{others}</ul>
""", narrow=True)


def build(page, MAIL, SITE):
    cards = "".join(f"""<div class="product">
<h3><a href="{s}/">{a['name']}</a></h3>
<p>{a['short']}</p>
<dl><dt>Price</dt><dd>{a['price']} per {a['unit']}</dd></dl>
</div>
""" for s, a in APIS.items())
    page("apis", "APIs for developers: jobs, tech stacks, files and PDFs · Minus Half",
     "Five pay-per-result APIs by Minus Half: job postings, website tech stacks, bulk HTTP requests, file downloads and PDF to text. From $0.15 per 1,000 results.", f"""
<section class="hero"><div class="wrap">
<h1>APIs you pay for by the result.</h1>
<p class="lede">Five small APIs for collecting public data and processing files in bulk. You pay per job, website, answer or file, with no subscription.</p>
</div></section>
<section><div class="wrap">
<h2>Live now</h2>
<div class="products">
{cards}</div>
</div></section>
<section><div class="wrap">
<h2>What they have in common</h2>
<div class="grid">
<div><h3>You set the most it can cost</h3><p>Give a run a spending limit and it stops there. Apart from a start fee of a fraction of a cent, you pay only for results you received.</p></div>
<div><h3>Most failures are free</h3><p>Links that don't open, sites that can't be read and PDFs without text are listed with the reason, at no charge.</p></div>
<div><h3>Changes only</h3><p>The job and tech stack APIs remember your last run, so a daily check can show just what is different.</p></div>
<div><h3>They follow the rules</h3><p>They read public pages, don't try to get around blocks, and say so when a site refuses automated visits.</p></div>
</div>
</div></section>
<section><div class="wrap">
<h2>Where they run</h2>
<p>All five run on <a href="{STORE.rstrip('/')}">Apify</a>, which provides the API keys, billing and scheduling. Its free plan includes $5 of credit a month, enough for about 10,000 jobs or 20,000 websites. You can try each API in the browser before writing any code.</p>
<p>Questions or a missing feature? Write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2 id="articles">From the data</h2>
<p><a href="../articles/hiring-systems/">Which hiring systems do companies use? 1.56 million open jobs compared</a></p>
<p><a href="../articles/platform-moves/">Where websites go when they leave WordPress, Wix or Shopify</a></p>
</div></section>
""")

    api_page(page, "job-postings", "Job Postings API: search 1.5 million open jobs · Minus Half",
     "Search 1.5 million open jobs, remote jobs by country and UK visa sponsor jobs, or track new and closed jobs at companies. $0.50 per 1,000 jobs.",
     "Find open jobs by title and place, or follow a list of companies and hear only about what changed.", f"""
<h2>Two ways to use it</h2>
<h3>Search by title and place</h3>
<p>Set <code>coverage</code> to <code>wide</code> to search a list of about 1.5 million open jobs from 25 hiring systems, including Greenhouse, Workable, Oracle, SAP SuccessFactors and UKG. Most searches finish in a few seconds.</p>
{call("job-postings", {"searchAllCompanies": True, "coverage": "wide", "titleKeywords": ["data analyst"], "locations": ["Canada"], "maxJobs": 5})}
<p>One of the five jobs it returned on January 1, 2027, shortened:</p>
{sample({"company": "MCAP", "title": "Senior Data Analyst", "locations": ["Toronto, Canada"]} | SAMPLES["job"])}
<h3>Follow companies</h3>
<p>Give it company domains and set <code>mode</code> to <code>changes</code>. The first run returns every open job. Later runs return only jobs that were added, edited or closed. If a job board is down, its jobs are not reported as closed.</p>
{call("job-postings", {"companies": ["ramp.com", "linear.app"], "mode": "changes", "titleKeywords": ["engineer*"]})}
<h2>Remote, UK visa sponsor and Swedish jobs</h2>
<h3>Remote jobs by country</h3>
<p>Many remote jobs are only open to people in certain countries. Add <code>remoteFrom</code> with a country or region, such as <code>Germany</code>, <code>Europe</code> or <code>Worldwide</code>, to get the remote jobs someone there can take.</p>
{call("job-postings", {"searchAllCompanies": True, "coverage": "wide", "titleKeywords": ["data engineer"], "remoteFrom": ["Germany"], "maxJobs": 5})}
<p>One of the five jobs it returned on January 1, 2027, shortened. <code>remoteArea</code> shows where you can live:</p>
{sample({"company": "Resend", "title": "Data Engineer", "locations": ["Europe"], "workplaceType": "remote", "remoteArea": {"scope": "region", "regions": ["Europe"], "countries": []}, "url": "https://jobs.ashbyhq.com/resend/36f64558-3043-40b0-b589-8a6a2d38f85e"})}
<h3>UK jobs at licensed visa sponsors</h3>
<p>Set <code>ukSponsorsOnly</code> to <code>true</code> to keep UK jobs at employers on the government's register for the Skilled Worker visa. Each job shows the register entry it was matched to, so you can check it. A licence doesn't mean that a particular job is sponsored, so ask the employer.</p>
{call("job-postings", {"searchAllCompanies": True, "coverage": "wide", "titleKeywords": ["nurse*"], "ukSponsorsOnly": True, "maxJobs": 5})}
<h3>Jobs in Sweden</h3>
<p>Set <code>coverage</code> to <code>sweden</code> to search the ads at Sweden's public employment service, read when you ask. There were about 42,000 on January 1, 2027. You also get the application deadline and the employer's company number. Most titles are in Swedish, so search for <code>utvecklare</code> as well as <code>developer</code>.</p>
<h2>Job list or live search?</h2>
<div class="table"><table>
<tr><th></th><th>Job list (<code>wide</code>)</th><th>Live search (<code>live</code>)</th></tr>
<tr><td>Covers</td><td>About 1.5 million jobs, 25 systems</td><td>About 9,000 boards on Greenhouse, Lever and Ashby</td></tr>
<tr><td>Freshness</td><td>Can be a few days old</td><td>Read when you ask</td></tr>
<tr><td>Speed</td><td>Seconds</td><td>Up to five minutes</td></tr>
<tr><td>Job descriptions</td><td>No</td><td>Yes, if you ask for them</td></tr>
</table></div>
<h2>When you don't need it</h2>
<p>If you follow a handful of companies and know their boards, you can read the public feeds yourself for free: <a href="https://developers.greenhouse.io/job-board.html">Greenhouse</a>, <a href="https://github.com/lever/postings-api">Lever</a> and <a href="https://developers.ashbyhq.com/docs/public-job-posting-api">Ashby</a> all document one. This API helps when you don't know which board a company uses, want to search many at once, or need to know when a job closes.</p>
<h2>Limits</h2>
<ul class="plain">
<li>Workday, SmartRecruiters, LinkedIn and Indeed are not covered.</li>
<li>In the job list, about a quarter of jobs have no proper company name and 17% have no posting date. Those fields are left empty or show the board's short name.</li>
<li>Remote searches return jobs clearly marked as remote, so they miss some. About 1 in 8 remote jobs don't say where you can live. Those are left out of <code>remoteFrom</code> unless you ask for them.</li>
<li>Visa sponsors are matched by company name. Sponsors registered under a different name than their brand are missed.</li>
<li>The remote filters don't work for the Swedish jobs, because that service doesn't mark remote jobs reliably.</li>
<li>You can follow companies on Greenhouse, Lever and Ashby only.</li>
</ul>
<p>The job list is made from two open datasets, <a href="https://huggingface.co/datasets/edwarddgao/open-apply-jobs">Open-Apply Jobs</a> (MIT) and <a href="https://huggingface.co/datasets/scholarweave/Jobs-Dataset-v2">OpenJobData</a> (Apache 2.0). Visa sponsors come from the <a href="https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers">register of licensed sponsors</a>, which contains public sector information licensed under the <a href="https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/">Open Government Licence v3.0</a>. Swedish jobs are <a href="https://data.arbetsformedlingen.se/">open data from Arbetsförmedlingen</a>, Sweden's public employment service (CC0).</p>
""")

    api_page(page, "tech-stack", "Tech Stack API: check websites and track changes · Minus Half",
     "Check which tools a list of websites uses, including those inside Google Tag Manager and DNS records, and see what changed. $0.25 per 1,000 sites.",
     "Give it a list of websites. It tells you which tools each one uses and, from the second run on, what was added or dropped.", f"""
<h2>It looks beyond the page</h2>
<p>Many of a company's tools don't show in its home page's code. We checked allbirds.com on January 1, 2027 and found 28:</p>
<div class="table"><table>
<tr><th>Where it was found</th><th>Tools</th><th>Examples</th></tr>
<tr><td>Home page</td><td>11</td><td>Shopify, Vue.js, Triple Whale, Attentive</td></tr>
<tr><td>Google Tag Manager</td><td>8</td><td>Meta Pixel, TikTok Pixel, Criteo, Yotpo</td></tr>
<tr><td>DNS records</td><td>9</td><td>Microsoft 365, DocuSign, Miro, Rippling</td></tr>
</table></div>
<p>A DNS record usually means the company proved to that vendor that it owns the domain. It is a good sign of an account, but the record can stay after the account is closed.</p>
<h2>Example</h2>
{call("tech-stack", {"sites": ["allbirds.com"], "trackerName": "my-list"})}
<p>The answer, shortened to three of the 28 tools:</p>
{sample({"site": "allbirds.com", "status": "ok", "firstCheck": True, "changed": False, "added": [], "removed": [], "technologies": [{"name": "Shopify", "category": "Ecommerce", "foundIn": "page", "version": None}, {"name": "Meta Pixel", "category": "Advertising", "foundIn": "tag manager", "version": None}, SAMPLES["dns"]], "checkedAt": "2027-01-01T12:49:03.561Z"})}
<h2>Tracking changes</h2>
<p>Run the same list again with the same <code>trackerName</code>. Each site is compared with its last check, and differences appear under <code>added</code> and <code>removed</code>. When something looks different the site is read again, up to three times, so a tool that only loads now and then isn't reported as dropped. To hear about particular tools only, list them under <code>watch</code>.</p>
<h2>Limits</h2>
<ul class="plain">
<li>It reads the home page, not the checkout or pages behind a login.</li>
<li>It doesn't run the page's scripts, so tools loaded by other scripts can be missed unless they are in Tag Manager.</li>
<li>It has rules for about 500 tools.</li>
<li>In a test of 500 mostly tech and retail sites, about 13% could not be read. Those are free.</li>
<li>Up to 1,000 websites in one run.</li>
</ul>
""")

    api_page(page, "http-requests", "Bulk HTTP Request API: send batch API calls from a list · Minus Half",
     "Send hundreds of HTTP requests from one list and get status, headers and parsed JSON in a table. Blocks and failures are free. $0.15 per 1,000 answers.",
     "Call an API once for every row in your list, without writing and hosting a script to do it.", f"""
<h2>Example</h2>
<p>Two simple requests, with one header added to both:</p>
{call("http-requests", {"urls": ["https://api.github.com/repos/apify/crawlee", "https://api.github.com/repos/nodejs/node"], "headers": {"Accept": "application/vnd.github+json"}})}
<p>Each answer is one row. The first one, shortened:</p>
{sample({"index": 0, "url": "https://api.github.com/repos/apify/crawlee", "method": "GET", "status": "ok", "statusCode": 200, "contentType": "application/json; charset=utf-8", "json": {"full_name": "apify/crawlee", "language": "TypeScript", "stargazers_count": 26899}, "bytes": 6655, "ms": 249})}
<h2>POST, PUT, PATCH and DELETE</h2>
<p>Use <code>requests</code> instead of <code>urls</code>. Each one has its own method, headers and body. Add a <code>label</code>, such as your customer number, to match each answer to your own records.</p>
{code(pretty({"requests": [{"url": "https://httpbin.org/post", "method": "POST", "label": "customer-17", "body": {"plan": "pro"}}]}))}
<p>These are sent once and never repeated automatically, because repeating a POST could create something twice. If the whole run is restarted by Apify, a request that was still waiting for its answer can be sent again.</p>
<h2>What is charged</h2>
<div class="table"><table>
<tr><th>Answer</th><th>Charged?</th></tr>
<tr><td>Success, and other answers such as 404</td><td>Yes</td></tr>
<tr><td>403 (refused) and 429 (too many requests)</td><td>No</td></tr>
<tr><td>500 and above (server error)</td><td>No</td></tr>
<tr><td>No answer, or it took too long</td><td>No</td></tr>
</table></div>
<h2>Sending an API key</h2>
<p>Put it in <code>headers</code>. Those are stored encrypted, and they are not passed on if an address redirects to another site. Headers inside a single request are stored as normal input, so don't put keys there.</p>
<h2>Limits</h2>
<ul class="plain">
<li>At most 10 requests at a time go to one website. The default is 5.</li>
<li>Answers are cut at 5 MB.</li>
<li>Addresses on private networks are refused.</li>
</ul>
""")

    api_page(page, "file-downloader", "Bulk File Downloader API: all PDFs from a page or list · Minus Half",
     "Download files from a list of links, or every PDF, image or spreadsheet linked on a web page. Finds duplicates. $0.30 per 1,000 files, failed links free.",
     "Point it at a page to save every file linked there, or give it your own list of links.", f"""
<h2>Collect files from a page</h2>
<p>This saves the first three PDFs linked on the IRS forms page:</p>
{call("file-downloader", {"pageUrls": ["https://www.irs.gov/forms-instructions-and-publications"], "fileTypes": ["pdf"], "maxFiles": 3})}
<p>One row for each file, with its own download link:</p>
{sample({"url": "https://www.irs.gov/pub/irs-pdf/p1.pdf", "status": "ok", "fileUrl": "https://api.apify.com/v2/key-value-stores/…", "fileName": "p1-20f07102.pdf", "contentType": "application/pdf", "bytes": 324302, "sha256": "b76c98a904265a8a25b0fd1a6cfebfe03dd29c1da4c661f2808515ae01c440ac", "duplicateOf": None, "foundOn": "https://www.irs.gov/forms-instructions-and-publications"})}
<p>Change <code>fileTypes</code> for other files, such as <code>xlsx</code>, <code>csv</code> or <code>jpg</code>. It reads the pages you list and doesn't follow links to the rest of the website.</p>
<h2>Download a list of links</h2>
{code(pretty({"urls": ["https://bitcoin.org/bitcoin.pdf"]}))}
<h2>Two problems it catches</h2>
<h3>A web page that pretends to be a file</h3>
<p>Many sites answer a dead PDF link with a normal page saying "not found". A simple script saves that page as a broken PDF. Here it is reported as an error, and it's free.</p>
<h3>The same file under two names</h3>
<p>Each file gets a SHA-256 fingerprint. If its content matches an earlier file in the run, <code>duplicateOf</code> says which one.</p>
<h2>Limits</h2>
<ul class="plain">
<li>Up to 10,000 files in a run, and up to 100 MB for each. The default is 50 MB.</li>
<li>Files that appear only after a page's scripts run are not found.</li>
<li>There is no single ZIP download. Each file has its own link.</li>
<li>Apify deletes saved files after a while, depending on your plan. Copy the ones you want to keep.</li>
</ul>
""")

    api_page(page, "pdf-to-text", "PDF to Text API: extract text from PDF links in bulk · Minus Half",
     "Extract text from a list of PDF links, with page numbers, page count and word count. $0.20 per 1,000 PDFs of any length. Scans and failures are free.",
     "Send links to PDFs and get their text back, ready for search, analysis or a language model.", f"""
<h2>Example</h2>
{call("pdf-to-text", {"urls": ["https://bitcoin.org/bitcoin.pdf"], "splitPages": True})}
<p>The answer, with the texts shortened:</p>
{sample({"url": "https://bitcoin.org/bitcoin.pdf", "status": "ok", "pages": 9, "pagesRead": 9, "words": 3559, "text": "Bitcoin: A Peer-to-Peer Electronic Cash System…", "pageTexts": [{"page": 1, "text": "Bitcoin: A Peer-to-Peer Electronic Cash System…"}], "bytes": 184292})}
<h2>Why page by page</h2>
<p>With <code>splitPages</code> on, each page's text comes with its number. If you search the text later, or give it to a language model, you can point back to the page an answer came from.</p>
<h2>Will it read my PDF?</h2>
<p>Open the file and try to select a sentence with the mouse. If you can, the text is stored in the file and this API can read it. If you can't, the page is a picture and needs text recognition (OCR), which this API doesn't do. Scans are reported as scans, free of charge.</p>
<h2>Price</h2>
<p>A PDF costs the same whether it has one page or 500. Password-protected files, scans, damaged files and links that aren't PDFs are free.</p>
<h2>Limits</h2>
<ul class="plain">
<li>Files up to 50 MB each.</li>
<li>Tables come out as lines of text, not as rows and columns.</li>
<li>Very long texts, over 4 MB, are saved as a separate file. The row then holds the first 100,000 characters.</li>
</ul>
<p>Need to find the PDFs first? The <a href="../file-downloader/">file downloader</a> collects every PDF linked on a page.</p>
""")
    article(page, SITE)
    moves_article(page, SITE)


SAMPLES = json.loads((ROOT / "tools" / "samples.json").read_text())


def article(page, SITE):
    d = json.loads((ROOT / "tools" / "hiring-systems.json").read_text())
    rows = d["rows"]
    out = ROOT / "articles" / "hiring-systems" / "hiring-systems-2027-01.csv"
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["hiring_system", "open_jobs", "career_sites", "median_open_jobs_per_site", "percent_of_sites_with_100_or_more_jobs"])
        w.writerows(rows)
    num = lambda x: f"{x:,.0f}" if x == int(x) else f"{x:,.1f}"
    big = sorted((r for r in rows if r[2] >= 400 or r[0] in ("SAP SuccessFactors", "Eightfold")), key=lambda r: -r[3])
    size = "\n".join(f"<tr><td>{r[0]}</td><td>{num(r[3])}</td><td>{r[4]}%</td><td>{r[2]:,}</td></tr>" for r in big)
    total = "\n".join(f"<tr><td>{r[0]}</td><td>{r[1]:,}</td><td>{r[2]:,}</td></tr>" for r in rows)
    title, desc = "Which ATS do companies use? 1.56 million open jobs compared", "We compared 1.56 million open jobs on 63,527 career sites and 25 applicant tracking systems: who uses which, how many jobs they have, and how long jobs stay open."
    url = f"{SITE}/articles/hiring-systems/"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": "2027-01-01", "url": url,
        "author": {"@type": "Person", "name": "Emre Bayram", "url": "https://www.linkedin.com/in/emre-bayram-4a169932/"}, "publisher": {"@type": "Organization", "name": "Minus Half", "url": SITE}})
    page("articles/hiring-systems", title, desc, f"""
<p class="kicker"><a href="../../apis/#articles">From the data</a></p>
<h1>Which hiring systems do companies use? We compared 1.56 million open jobs</h1>
<p class="meta">By Emre Bayram · January 2027</p>
<p class="lede">When a company posts a job on its own website, the page usually runs on a hiring system, also called an applicant tracking system (ATS), such as Greenhouse, Workable or Oracle. We looked at 1,556,968 open jobs on 63,527 career sites to see which systems large and small employers use.</p>
<ul class="plain">
<li><b>Most employers have very few openings.</b> Half of the career sites list six jobs or fewer. The top 1% hold 37% of all the jobs.</li>
<li><b>The system hints at the employer's size.</b> A typical site on Eightfold lists 322 jobs. On BambooHR, it lists four.</li>
<li><b>Many openings are old.</b> On Greenhouse, Lever and Ashby, 42% of open jobs were published more than 90 days ago.</li>
</ul>

<h2>Half of career sites list six jobs or fewer</h2>
<p>The average site has 24.5 open jobs, but that number is pulled up by a few giants. In the middle of the list is a site with six. One in six has a single opening.</p>
<p>At the other end, 127 sites have 1,000 jobs or more. The largest 635 sites, 1% of the total, hold 37% of the jobs, and the largest 10% hold 70%. A job search that covers only well-known employers therefore sees many of the jobs but few of the companies.</p>

<h2>Large and small employers use different systems</h2>
<p>The table shows the median: half of the sites on that system have more open jobs, and half have fewer.</p>
<div class="table"><table>
<tr><th>Hiring system</th><th>Median open jobs per site</th><th>Sites with 100+ jobs</th><th>Sites counted</th></tr>
{size}
</table></div>
<p>Three groups stand out:</p>
<ul class="plain">
<li><b>Very large employers:</b> Eightfold, SAP SuccessFactors and Oracle. More than a third of Oracle's sites, and about three quarters of the other two, list at least 100 jobs.</li>
<li><b>Mid-size employers:</b> Cornerstone, UKG Pro and Dayforce, with a median between 16 and 24.</li>
<li><b>Smaller employers:</b> most of the rest. Greenhouse, Lever and Ashby, the names best known in tech, sit here too, with a median between seven and nine.</li>
</ul>
<p>The Eightfold and SuccessFactors figures come from only 85 and 168 sites, so treat them as a rough guide.</p>

<h2>Four in ten openings are more than 90 days old</h2>
<p>Greenhouse, Lever and Ashby publish the date each job first went up. We compared 75 random jobs with the original boards: 74 dates matched, and one job could no longer be found.</p>
<div class="table"><table>
<tr><th>Published</th><th>Greenhouse</th><th>Lever</th><th>Ashby</th></tr>
<tr><td>In the last 30 days</td><td>31%</td><td>22%</td><td>32%</td></tr>
<tr><td>31 to 90 days ago</td><td>29%</td><td>24%</td><td>33%</td></tr>
<tr><td>91 days to a year ago</td><td>29%</td><td>33%</td><td>31%</td></tr>
<tr><td>More than a year ago</td><td>11%</td><td>21%</td><td>5%</td></tr>
</table></div>
<p>An old posting isn't necessarily a fake one. Some roles are hard to fill, and some companies keep one posting open to hire many people or to collect applications. A company can also take a job down and post it again, which resets the date. But if you are applying, or building a job site, the date is worth showing.</p>

<h2>Jobs and sites for each system</h2>
<div class="table"><table>
<tr><th>Hiring system</th><th>Open jobs</th><th>Career sites</th></tr>
{total}
</table></div>
<p><a href="hiring-systems-2027-01.csv" download>Download the table as CSV</a>. You can use it freely with a link to this page.</p>

<h2>What these numbers don't show</h2>
<ul class="plain">
<li><b>This is not market share.</b> It counts the career sites two open datasets could find. Some systems are easier to find than others.</li>
<li><b>Big names are missing.</b> Workday, SmartRecruiters, iCIMS and Taleo are not included. Many large employers use them.</li>
<li><b>A career site isn't always one company.</b> Large groups can have several sites, each counted separately.</li>
<li><b>The largest Oracle sites may be cut off.</b> The data stops at 10,000 jobs for a site.</li>
<li><b>It leans towards the United States.</b> Several of these systems are sold mainly there.</li>
</ul>

<h2>How we counted</h2>
<p>The jobs come from two open datasets, <a href="https://huggingface.co/datasets/edwarddgao/open-apply-jobs">Open-Apply Jobs</a> (MIT license, December 31, 2026) and <a href="https://huggingface.co/datasets/scholarweave/Jobs-Dataset-v2">OpenJobData</a> (Apache 2.0, December 29, 2026). From the second one we kept only jobs seen in its last five days. We removed repeated links and repeated job numbers within a career site. On January 1, 2027 we opened 250 jobs from the list. Weighted by the size of each system, 89% were confirmed open, about 1% were gone, and the rest could not be checked automatically.</p>
<p>The same list is behind our <a href="../../apis/job-postings/">Job Postings API</a>, where you can search it by title and place.</p>
<script type="application/ld+json">{ld}</script>
""", narrow=True)


def moves_article(page, SITE):
    d = json.loads((ROOT / "tools" / "platform-moves.json").read_text())
    out = ROOT / "articles" / "platform-moves" / "platform-moves-2026-12.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["left", "moved_to", "websites_december_2026", "websites_november_2026"])
        w.writerows(d["pairs"])
    pair = {(a, b): (dec, nov) for a, b, dec, nov in d["pairs"]}
    (moved, moved_nov), (coded, coded_nov) = d["moved"], d["code"]
    rows = "\n".join(f"<tr><td>{a}</td><td>{known:,}</td><td>{nxt:,}</td><td>{astro:,}</td><td>{code / known:.0%}</td></tr>"
        for a, used, known, code, nxt, astro, *_ in sorted(d["platforms"], key=lambda r: -r[2]))
    versus = "\n".join(f"<tr><td>{a} → {b}</td><td>{pair[a, b][0]:,}</td><td>{pair[b, a][0]:,}</td><td>{pair[a, b][1]:,}</td><td>{pair[b, a][1]:,}</td></tr>"
        for a, b in [("WordPress", "Shopify"), ("WooCommerce", "Shopify"), ("Wix", "WordPress"), ("WordPress", "Webflow"), ("Squarespace", "WordPress"), ("Magento", "Shopify"), ("PrestaShop", "Shopify"), ("BigCommerce", "Shopify"), ("Wix", "Squarespace")])
    wp = next(r for r in d["platforms"] if r[0] == "WordPress")
    woo, back = pair["WooCommerce", "Shopify"], pair["Shopify", "WooCommerce"]
    title = "Where websites go when they leave WordPress, Wix or Shopify"
    desc = f"We compared 11.1 million websites month by month. Of {moved:,} that left a big platform for a known new one, most moved to Next.js or Astro."
    url = f"{SITE}/articles/platform-moves/"
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": "2027-01-02", "url": url,
        "author": {"@type": "Person", "name": "Emre Bayram", "url": "https://www.linkedin.com/in/emre-bayram-4a169932/"}, "publisher": {"@type": "Organization", "name": "Minus Half", "url": SITE}})
    page("articles/platform-moves", title, desc, f"""
<p class="kicker"><a href="../../apis/#articles">From the data</a></p>
<h1>{title}</h1>
<p class="meta">By Emre Bayram · January 2027</p>
<p class="lede">We compared public data on 11.1 million websites from October to December 2026, looking for sites that dropped a website platform and started using something else in December. We could name the new home of {moved:,} of them.</p>
<ul class="plain">
<li><b>Most moved to code.</b> {coded:,} of the {moved:,} now use Next.js or Astro, two tools developers use to build websites in code. That is about seven in ten after allowing for errors. November looked the same: {coded_nov:,} of {moved_nov:,}.</li>
<li><b>Few went the other way.</b> In December, 420 sites left Next.js or Astro for one of the ten platforms we followed.</li>
<li><b>More stores move to Shopify than away from it.</b> {woo[0]} stores went from WooCommerce to Shopify, and {back[0]} from Shopify to WooCommerce.</li>
</ul>
<p>The counts on this page are raw, and some are wrong. We visited 505 of these sites ourselves, and 89% had moved as the data said.</p>

<h2>Most moves we could name were to code</h2>
<p>The table covers sites that dropped a platform in December and started using another platform, Next.js or Astro in the same month.</p>
<div class="table"><table>
<tr><th>Left</th><th>Sites with a known new home</th><th>To Next.js</th><th>To Astro</th><th>Share to either</th></tr>
{rows}
</table></div>
<p>A store that left WooCommerce and WordPress together is counted in both rows. Going from WooCommerce to plain WordPress is not counted as a move, because WooCommerce runs on WordPress.</p>
<p>About one in five of the sites we checked that went from WordPress to Next.js or Astro still showed signs of WordPress. Some companies keep it for writing and put a new front on top, so not all of them have really left.</p>
<p>We can't see why sites move. AI tools have made writing code cheaper, which may be part of it, but this data can't show that.</p>

<h2>WordPress isn't emptying out</h2>
<p>The {wp[2]:,} WordPress sites with a known new home are about {wp[2] / wp[1]:.1%} of the {wp[1] / 1e6:.1f} million WordPress sites we compared. It has the most departures mainly because it has by far the most sites.</p>
<p>Size matters in the other direction too. Just under 600,000 of the sites we compared used Next.js or Astro, and the 420 that left them for a platform are 0.07% of those. The {coded:,} that went from a platform to code are about 0.2% of the sites on those platforms. So the flow to code is about three times as strong, not 20 times as the raw counts suggest.</p>

<h2>Platform against platform</h2>
<p>Each row shows moves in the direction of the arrow, and back. A store that ran WooCommerce on WordPress can be in both of the first two rows.</p>
<div class="table"><table>
<tr><th>Move</th><th>December</th><th>Back</th><th>November</th><th>Back</th></tr>
{versus}
</table></div>
<ul class="plain">
<li><b>WooCommerce to Shopify</b> is the clearest pattern: more than four to one in both months. All 48 stores we checked that way had moved, and 39 of 44 the other way.</li>
<li><b>WordPress gains from Wix</b> in both months, and loses to Webflow in both.</li>
<li><b>WordPress and Squarespace</b> have no clear winner. December favoured WordPress, and November was nearly even.</li>
</ul>
<p>Some of these counts are small, so a difference of a few dozen sites means little.</p>
<p><a href="platform-moves-2026-12.csv" download>Download every move as CSV</a>. You can use it freely with a link to this page.</p>

<h2>What these numbers don't show</h2>
<ul class="plain">
<li><b>Most departures have no known destination.</b> In December, about 48,000 sites stopped showing WordPress, and we could name the new home of one in five. The rest may use something we didn't follow, hide what they use, or have been missed by the detection. We left them out.</li>
<li><b>We followed ten platforms and two code tools.</b> Sites that moved to anything else, such as Framer or plain HTML, are not in the totals. Another choice of tools would give another share.</li>
<li><b>Closed sites aren't counted.</b> A site had to be read in all three months.</li>
<li><b>Two months isn't a trend.</b> November and December agree, but we haven't looked further back.</li>
</ul>

<h2>How we counted</h2>
<p>The data comes from the <a href="https://httparchive.org">HTTP Archive</a>, which opens millions of popular websites every month and records the technologies it detects. We used its mobile visits. A site counts as having left a platform if the platform was seen in October and November, and was missing from both its home page and one inner page in December. The new tool had to be seen in December and in none of the four months before. November was counted the same way, one month earlier.</p>
<p>On January 2, 2027 we visited a random sample of sites from ten common moves, and could read 505 of them. In 450, the old platform was gone and the new one was there. The result ranged from 79% for WordPress to Next.js or Astro up to 100% for WooCommerce to Shopify. Moves outside those ten were not checked. For the seven in ten estimate, we assumed they are wrong about as often.</p>
<p>To follow your own list of websites, our <a href="../../apis/tech-stack/">Tech Stack API</a> shows what each one uses and what changed since your last check.</p>
<script type="application/ld+json">{ld}</script>
""", narrow=True)
