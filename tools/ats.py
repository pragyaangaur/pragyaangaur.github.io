"""Build the ATS resume at resume-for-machines/: a plain HTML page and a Word file.

No LaTeX, no icons, no columns or tables. Standard headings in the order applicant tracking
systems expect, dates on every entry, plain URLs, and a Skills section for keyword matching.
Run from the repository root: python3 tools/ats.py
"""

import os
import re
from html import escape

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

OUT = "resume-for-machines/"
NAME = "Pragyaan Gaur"
CONTACT = ["Email: pragyaangaur12@gmail.com", "Website: pragyaangaur.dev", "LinkedIn: linkedin.com/in/pragyaangaur",
           "GitHub: github.com/pragyaangaur", "ORCID: orcid.org/0009-0009-4037-2478", "Location: Agartala, India"]

EDUCATION = [("National Institute of Technology Agartala", "Bachelor of Technology in Engineering Physics", "Agartala, India", "2025 - 2029",
              ["CGPA: 9.05/10, Department Rank 1"])]

# (organisation, title, place, dates, bullets)
EXPERIENCE = [
    ("Indian Institute of Technology Delhi", "Research Intern, Solar Physics", "New Delhi, India", "Dec 2026 - Jan 2027",
     ["Measuring the speed and damping of propagating MHD waves in the solar corona from CoMP Doppler data, using time-distance seismology. Supervisor: Dr. Nitin Yadav.",
      "Attended the ASI symposium on coronal observations."]),
    ("Max Planck Institute for Solar System Research", "Research Intern, Solar Physics", "Gottingen, Germany", "Apr 2026 - Jul 2026",
     ["Combined 900,000 classifications from 12,323 citizen-science volunteers into one daily sunspot record with propagated uncertainty. Supervisor: Dr. Natalie Krivova."]),
    ("SkyCatcher", "Founder and Inventor", "Agartala, India", "Jul 2024 - Present",
     ["Designed an in-chimney reactor that converts industrial SO2 into sulphuric acid, reaching 88.6% conversion at 745 K on a bench rig (TRL 4).",
      "Filed Indian patent application 202511133887 (complete specification, Sep 2026) and modelled the reactor flow with SU2 CFD.",
      "Raised over USD 30,000 in grants from beVisioneers (Mercedes-Benz Fellowship) and Emergent Ventures."]),
]

# (title, area, date, bullets)
RESEARCH = [
    ("Discrete Geometry", "Combinatorics, Lean 4", "Dec 2026",
     ["With Astra 6.3, developed 194 manuscripts (1,006 pages) on convex hulls, finite geometry and codes. Lean 4 covers 7 principal hull results, supporting proofs in 147 papers and 145 principal declarations across 40 further papers. Independent review pending. [Zenodo](https://doi.org/10.5281/zenodo.25658397)"]),
    ("Magnus Turning Invariants", "Classical mechanics", "Sep 2026",
     ["Derived exact turning invariants for a spinning projectile under quadratic drag and proved a non-existence result. arXiv:2609.30305, under review."]),
    ("Maximum Convex Hull of a Polyhex", "Combinatorics, Lean 4", "Sep 2026",
     ["Resolved a 2008 open question of Sascha Kurz with a Lean 4 proof and an exhaustive search. arXiv:2609.30310, OEIS A399934."]),
    ("NumPy and EinsteinPy Lean Check", "Formal verification, differential testing", "Nov 2026",
     ["Modelled NumPy and EinsteinPy in Lean 4 and tested the models against the real libraries: 294 properties proved and 88 bug records, 50 of them new upstream. Also checked India’s 2023 criminal code ([BNS](https://doi.org/10.2139/ssrn.7800904)) in Lean 4, found 9 drafting defects and sent the report to the national government."]),
    ("The Melting Temperature of a Next-Token Distribution", "LLMs, statistical mechanics", "Oct 2026",
     ["Derived a closed-form melting temperature for softmax sampling and confirmed it on 12 models across a 976x range of vocabulary sizes. Published 8 negative results on hallucination detection."]),
    ("Ship of Theseus", "LLM interpretability, model merging", "Nov 2026",
     ["Replaced Qwen with DeepSeek layer by layer; in 1,745 of 1,920 answers the hybrid named neither model."]),
    ("Pain Axis Steering Studies and Cellblock", "Activation steering, multi-agent LLMs", "Oct 2026",
     ["Steered Qwen 2.5 models along published Pain Axis directions in negotiation and idle-choice experiments. Reviewed by Cameron Berg.",
      "Ran the Stanford Prison Experiment 192 times with LLM agents, with a preregistered confirmatory run."]),
    ("Magnetic Limb-Darkening Audit", "Stellar atmospheres", "Sep 2026",
     ["Showed that a 2024 Nature Astronomy result rests on a single coefficient."]),
    ("Hyperbolic Polyplets and A189077", "Enumerative combinatorics, C", "Sep 2026",
     ["Computed term 8 of OEIS A390200 (1,261,889) with two independent programs and extended A189077 from 16 to 70 terms."]),
    ("How Long Is a Game of Uno?", "Probability, simulation", "Oct 2026",
     ["Derived a (27/19)NM law for game length from 58 million simulated games. arXiv:2610.14076."]),
]

PUBLICATIONS = [
    "P. Gaur. Magnus turning invariants. arXiv:2609.30305 (2026). Under review.",
    "P. Gaur. The maximum area of the convex hull of a polyhex. arXiv:2609.30310 (2026).",
    "P. Gaur. How long is a game of Uno? arXiv:2610.14076 (2026).",
    "P. Gaur. The melting temperature of a next-token distribution. Zenodo, doi:10.5281/zenodo.23219064 (2026).",
    "P. Gaur. Rate-independent limits on a sulphating, self-renewing oxide catalyst: exact master-equation results with lattice kinetic Monte Carlo checks. ChemRxiv, doi:10.26434/chemrxiv.15009719 (2026).",
    "P. Gaur. Indian patent application 202511133887, in-stack SO2 to sulphuric acid reactor (2026).",
]

PROJECTS = [
    ("Paperlane", "Python, Lean 4, GitHub Actions", "Nov 2026",
     ["Built a service that finds the Lean code behind mathematics papers on arXiv and Hexagon and checks daily that it compiles; over 280 of 350+ projects build. Anyone can paste a paper link for a fresh check.",
      "Reached 4,000 mathematicians at MIT, CMU and UChicago; Columbia's Prove2Me imports its data daily."]),
    ("SETU", "Python, NumPy, space weather", "Sep 2026",
     ["Forecast geomagnetically induced currents for the North East Indian grid with a 19,000-parameter network written in NumPy; 114 live forecasts, 0 false alarms.",
      "Regional Runner-up, IET India Scholarship Award."]),
    ("VIctory for macOS", "C, Wine, D3DMetal, Apple Silicon", "Nov 2026",
     ["Brought a Windows game runtime to Apple Silicon Macs: 520+ GitHub stars, 200+ contributors and 900+ pull requests.",
      "Featured in PCMag, heise, Firstpost and Fireship. Taken down under the DMCA in Dec 2026."]),
    ("Inkwell", "C, Alpine Linux, on-device LLM", "Oct 2026",
     ["Built a Linux userspace for a jailbroken Kindle Paperwhite 3 with an offline LLM chatbot. Featured on Hackaday."]),
    ("Heliox", "Python, Rust", "Nov 2026",
     ["Rebuilt the core of SunPy from scratch with Rust kernels up to 390x faster."]),
    ("Solar Filament Segmentation Challenge", "PyTorch, U-Net, computer vision", "Oct 2026",
     ["Fused five U-Nets for panoptic segmentation of solar filaments; finished 67th in the NSO Kaggle competition."]),
    ("rdgeneric", "C, portability", "Oct 2026",
     ["Rewrote early Minecraft as one freestanding C file running on five platforms down to a 486."]),
]

OPEN_SOURCE = [
    "SunPy: 4 merged pull requests (#8890, #8720, #8706, #8741).",
    "SU2: 5 merged pull requests (#3048, #3021, #2940, #2897, #2867) and a merged tutorial (Tutorials #90, website #236).",
    "EinsteinPy: 6 merged pull requests (#724, #726, #710, #706, #704, #697).",
    "NumPy: 1 merged pull request (#33306).",
]

SKILLS = [
    ("Programming Languages", "Python, C, C++, Rust, JavaScript, TypeScript, Lean 4, Swift, Java, Bash"),
    ("Machine Learning", "PyTorch, Hugging Face Transformers, OpenCV"),
    ("Python Libraries", "NumPy, SciPy, pandas, Matplotlib, SymPy, Astropy, SunPy, FastAPI"),
    ("JavaScript and Web", "React, Next.js, Vite, Tailwind CSS, Node.js, MongoDB"),
    ("Scientific Computing", "SU2 (CFD), Qiskit, Mathlib, Physlib, PyO3"),
    ("Tools", "Git, Docker, Linux, LaTeX"),
]

AWARDS = [
    "Emergent Ventures Fellow, Mercatus Center",
    "beVisioneers: The Mercedes-Benz Fellowship, Fellow and EUR 20,000 Pioneer Project Scholarship",
    "Stanford Global Sustainability Challenge, Honourable Mention and South Asia Winner (2026)",
    "Young Voices Award, Global Top 10 (2024)",
    "Pulitzer Center Fighting Words Poetry Contest, First Place; Local Letters for Global Change, Global Top 10",
    "LeetCode Knight",
]


GOATCOUNTER = '<script data-goatcounter="https://pragyaan-dev.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n'


def sections():
    """Every section as (heading, list of (title line, subtitle line, bullets))."""
    yield "Education", [(f"{o}, {p}", f"{t} | {d}", b) for o, t, p, d, b in EDUCATION]
    yield "Experience", [(f"{t}, {o}", f"{p} | {d}", b) for o, t, p, d, b in EXPERIENCE]
    yield "Research", [(t, f"{a} | {d}", b) for t, a, d, b in RESEARCH]
    yield "Publications", [(None, None, PUBLICATIONS)]
    yield "Projects", [(t, f"{a} | {d}", b) for t, a, d, b in PROJECTS]
    yield "Open Source Contributions", [(None, None, OPEN_SOURCE)]
    yield "Skills", [(None, None, [f"{k}: {v}" for k, v in SKILLS])]
    yield "Awards", [(None, None, AWARDS)]


LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")


def linked(text):
    """Bullet text as HTML, with [label](url) turned into a link."""
    return LINK.sub(r'<a href="\2">\1</a>', escape(text))


def add_linked(p, text):
    """Add bullet text to a Word paragraph, with [label](url) turned into a link."""
    parts = LINK.split(text)
    for i in range(0, len(parts), 3):
        p.add_run(parts[i])
        if i + 1 < len(parts):
            r = p.add_run(parts[i + 1])
            r.underline = True
            h = OxmlElement("w:hyperlink")
            h.set(qn("r:id"), p.part.relate_to(parts[i + 2], RELATIONSHIP_TYPE.HYPERLINK, is_external=True))
            r._r.addprevious(h)
            h.append(r._r)


def html():
    body = [f"<h1>{NAME}</h1>", "<p>" + " | ".join(escape(c) for c in CONTACT) + "</p>"]
    for heading, items in sections():
        body.append(f"<h2>{heading}</h2>")
        for title, sub, bullets in items:
            if title:
                body.append(f"<h3>{escape(title)}</h3><p>{escape(sub)}</p>")
            body.append("<ul>" + "".join(f"<li>{linked(b)}</li>" for b in bullets) + "</ul>")
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>{NAME} Resume</title>\n<link rel="icon" href="/favicon.png">\n'
            '<meta name="robots" content="noindex">\n'
            '<style>body{max-width:760px;margin:40px auto;padding:0 20px;font:15px/1.5 Arial,Helvetica,sans-serif;color:#111}'
            'h1{font-size:26px;margin:0 0 4px}h2{font-size:17px;text-transform:uppercase;border-bottom:1px solid #999;margin:24px 0 8px}'
            'h3{font-size:15px;margin:10px 0 0}h3+p{margin:0;color:#444}ul{margin:4px 0;padding-left:20px}p{margin:0}'
            '.dl{margin:8px 0 0}@media print{.dl{display:none}body{margin:0 auto;max-width:none;padding:0;font-size:10.5px;line-height:1.35}h1{font-size:20px}h2{font-size:12.5px;margin:9px 0 4px}h3{font-size:10.5px;margin:5px 0 0}ul{margin:1px 0}}@page{margin:11mm 13mm}</style>\n</head>\n<body>\n'
            + "\n".join(body[:2])
            + f'\n<p class="dl"><a href="Pragyaan%20Gaur%20Resume.docx">Download as Word (.docx)</a> | <a href="Pragyaan%20Gaur%20Resume.pdf">Download as PDF</a></p>\n'
            + "\n".join(body[2:]) + "\n</body>\n</html>\n")


def docx():
    d = Document()
    st = d.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(10.5)
    for s in d.sections:
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Pt(46)
    p = d.add_paragraph()
    r = p.add_run(NAME)
    r.bold, r.font.size = True, Pt(18)
    d.add_paragraph(" | ".join(CONTACT))
    for heading, items in sections():
        h = d.add_heading(heading.upper(), level=2)
        h.paragraph_format.space_before = Pt(10)
        for title, sub, bullets in items:
            if title:
                p = d.add_paragraph()
                p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(4), Pt(0)
                p.add_run(title).bold = True
                p.add_run("\n" + sub).italic = True
            for b in bullets:
                p = d.add_paragraph(style="List Bullet")
                add_linked(p, b)
                p.paragraph_format.space_after = Pt(0)
    d.core_properties.title, d.core_properties.author = f"{NAME} Resume", NAME
    d.save(OUT + f"{NAME} Resume.docx")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with open(OUT + "index.html", "w") as f:
        f.write(html())
    docx()
    # The PDF is the same page printed by headless Chrome, so its text stays plain and selectable.
    import subprocess
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless", "--disable-gpu",
                    "--no-pdf-header-footer", f"--print-to-pdf={os.path.abspath(OUT + NAME + ' Resume.pdf')}",
                    "file://" + os.path.abspath(OUT + "index.html")], check=True, capture_output=True)
    # The view counter goes in after printing, so building the PDF does not count as a visit.
    with open(OUT + "index.html") as f:
        page = f.read()
    with open(OUT + "index.html", "w") as f:
        f.write(page.replace("</head>", GOATCOUNTER + "</head>", 1))
    print("wrote", OUT)
