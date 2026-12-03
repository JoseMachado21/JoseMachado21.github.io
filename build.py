"""Generate the English and Portuguese static pages for GitHub Pages."""

from html import escape
from pathlib import Path

from site_content import FEATURED_SKILLS, ICONS, PROJECTS, SKILLS

ROOT = Path(__file__).resolve().parent
BASE = "https://josemachado21.github.io/"
GITHUB = "https://github.com/JoseMachado21"
LINKEDIN = "https://linkedin.com/in/jose-machado-282b88334"
EMAIL = "zepedromachado021@gmail.com"
PHONE = "+351 914 594 869"
TITLE = "José Machado | Junior Software Engineer | C# & .NET"
PROFILE = (
    "Licenciado em Engenharia Informática com experiência profissional no desenvolvimento de software de ponta a ponta. Tenho conhecimentos em C#, .NET, Java, Kotlin e Python, com competências em desenvolvimento mobile e web, integração de APIs REST, bases de dados, arquitetura e testes automatizados. Interesso-me por backend, full-stack e inteligência artificial.",
    "Computer Engineering graduate with professional experience in end-to-end software development. My technical skills include C#, .NET, Java, Kotlin and Python, alongside mobile and web development, REST API integration, databases, architecture and automated testing. My interests include backend, full-stack development and artificial intelligence.",
)
DESCRIPTIONS = (
    "Portefólio de José Machado, Junior Software Engineer. Projetos, experiência e competências em C#, .NET, Java, Kotlin e Python.",
    "José Machado, Junior Software Engineer. Explore software projects, professional experience and skills in C#, .NET, Java, Kotlin and Python.",
)
SECTIONS = (
    ("projects", "Projetos", "Projects"),
    ("experience", "Experiência", "Experience"),
    ("skills", "Competências", "Skills"),
    ("education", "Formação", "Education"),
    ("certificates", "Certificados", "Certificates"),
    ("activities", "Atividades", "Activities"),
    ("contact", "Contactos", "Contact"),
)
EXPERIENCE = (
    ("Liderei o desenvolvimento de uma aplicação Android à medida para gerir stocks e inventário da empresa.", "Led the development of a tailored Android application for company stock and inventory management."),
    ("Concebi a interface e a experiência de utilização e implementei a lógica dos processos de inventário.", "Designed the UI/UX and implemented the application logic for inventory workflows."),
    ("Integrei APIs REST, defini a arquitetura da base de dados na cloud e geri o controlo de versões ao longo do desenvolvimento.", "Integrated REST APIs, designed the cloud database architecture and managed version control throughout development."),
)
CERTIFICATES = (
    ("NDC Porto 2023 – Volunteer Crew", "NDC Porto 2023 – Volunteer Crew", "18–20 out. 2023 · NDC Conferences", "18–20 Oct 2023 · NDC Conferences", "ndc_porto_2023.pdf"),
    ("UP LAB: IA Sem Limites nas Empresas", "UP LAB: AI Without Limits in Business", "16 out. · Exponor", "16 Oct · Exponor", "up_lab_ai_companies.pdf"),
    ("UP LAB: IA e Redefinição de Valor", "UP LAB: AI and Value Redefinition", "16 out. · Exponor", "16 Oct · Exponor", "up_lab_ai_tourism.pdf"),
    ("UP – Formação Contínua e Recursos Humanos", "UP – Continuing Education and Human Resources", "15–16 out. · Exponor", "15–16 Oct · Exponor", "up_exponor_event.pdf"),
)
INTERESTS = (
    ("Desenvolvimento de software", "Software Development"), ("Inteligência artificial", "Artificial Intelligence"),
    ("Tecnologia", "Technology"), ("Futebol", "Football"), ("Edição de vídeo", "Video Editing"),
    ("Inovação digital", "Digital Innovation"),
)


def link(label, url, classes="", attributes=""):
    return f'<a class="{classes}" href="{escape(url, quote=True)}"{attributes}>{escape(label)}</a>'


def tags(labels, show_icons=False, highlight=False):
    items = []
    for label in labels:
        icon = ICONS.get(label)
        asset = f"assets/icons/{icon}.svg"
        artwork = ""
        if show_icons and icon and (ROOT / asset).is_file():
            artwork = f'<img src="{asset}" width="15" height="15" alt="" loading="lazy" decoding="async"> '
        featured = " featured-tag" if highlight and label in FEATURED_SKILLS else ""
        items.append(f'<li class="tag{featured}">{artwork}{escape(label)}</li>')
    return f'<ul class="tags" role="list">{"".join(items)}</ul>'


def bullets(items, lang):
    return '<ul class="checks">' + "".join(f"<li>{escape(item[lang])}</li>" for item in items) + "</ul>"


def section(key, name, content, secondary=False):
    variant = " secondary-section" if secondary else ""
    return f'<section class="section{variant}" id="{key}" aria-labelledby="{key}-heading"><h2 id="{key}-heading">{escape(name)}</h2>{content}</section>'


def project_card(project, lang):
    project_id = project["id"]
    images = project.get("images", ())
    images_html = ""
    if images:
        shots = "".join(
            f'<img src="{src}" width="{width}" height="{height}" alt="{escape((pt, en)[lang])}" loading="lazy" decoding="async">'
            for src, pt, en, width, height in images
        )
        caption = ("Capturas do relatório académico", "Screenshots from the academic report")[lang]
        images_html = f'<figure class="screens">{shots}<figcaption>{caption}</figcaption></figure>'
    links = "".join(link((pt, en)[lang], url, "button outline") for pt, en, url in project.get("links", ()))
    links_html = f'<div class="actions project-actions">{links}</div>' if links else ""
    variant = " project-gallery" if images else ""
    return f"""<article id="{project_id}" class="card project{variant}" aria-labelledby="{project_id}-heading">
  <div class="project-content">
    <p class="eyebrow">{escape(project["kind"][lang])}</p>
    <h3 id="{project_id}-heading">{escape(project["title"][lang])}</h3>
    <p>{escape(project["description"][lang])}</p>
    {bullets(project["highlights"], lang)}
    {tags(project["tech"])}
    {links_html}
  </div>{images_html}
</article>"""


def render(lang):
    def tr(pt, en):
        return (pt, en)[lang]

    lang_code = tr("pt-PT", "en")
    canonical = tr(BASE + "pt.html", BASE)
    other = tr("./", "pt.html")
    other_code = tr("en", "pt-PT")
    theme_label = tr("Tema claro", "Light theme")
    headings = {key: tr(pt, en) for key, pt, en in SECTIONS}
    nav = "".join(link(headings[key], "#" + key) for key in ("projects", "experience", "skills", "contact"))
    projects = "".join(project_card(project, lang) for project in PROJECTS)
    skill_cards = "".join(f'<div class="card skill-card"><h3>{escape(cat)}</h3>{tags(items, True, True)}</div>' for cat, items in SKILLS.items())

    assets_note = ""
    if (ROOT / "docs/lz_proof.pdf").is_file():
        assets_note = f'<div class="actions">{link(tr("Carta de recomendação (PDF)", "Letter of recommendation (PDF)"), "docs/lz_proof.pdf", "button outline")}</div>'
    experience = f"""<article class="card timeline">
  <p class="eyebrow">{tr("set. 2025 – abr. 2026", "Sep 2025 – Apr 2026")}</p>
  <h3>{tr("Programador de Software", "Software Developer")}</h3>
  <p class="organization">LZ Soluções de Higiene · Vila das Aves, Portugal</p>
  {bullets(EXPERIENCE, lang)}
  {tags(("Android SDK", "REST APIs", "API Integration", "UI/UX Design"))}
  {assets_note}
</article>"""
    education = f"""<div class="card education-card">
  <div><p class="eyebrow">{tr("set. 2023 – jun. 2026", "Sep 2023 – Jun 2026")}</p>
    <h3>{tr("Licenciatura em Engenharia Informática", "Bachelor’s Degree in Computer Engineering")}</h3>
    <p class="organization">Universidade Lusófona do Porto</p>
    {link(tr("Ver diploma (PDF)", "View degree diploma (PDF)"), "docs/diploma_licenciatura.pdf", "button outline")}
  </div>
  <p class="grade"><strong>17/20</strong><span>{tr("Projeto Final de Curso", "Final Degree Project")}</span></p>
</div>"""
    certificates = []
    for pt, en, date_pt, date_en, filename in CERTIFICATES:
        certificate = link(
            tr("Ver certificado (PDF)", "View certificate (PDF)"),
            "docs/" + filename,
            "text-link",
            f' aria-label="{escape(tr("Ver certificado de ", "View certificate for ") + tr(pt, en))}"',
        )
        certificates.append(f'<li><h3>{escape(tr(pt, en))}</h3><p>{tr(date_pt, date_en)}</p>{certificate}</li>')
    certificate_list = '<ul class="card certificate-list" role="list">' + "".join(certificates) + "</ul>"
    activities = f"""<div class="card compact">
  <h3>{tr("Treinador de Futebol Sub-11", "Under-11 Football Coach")} · GD Delães</h3>
  <p>{tr("Coordenação de equipa, orientação de jovens atletas e comunicação em treinos e jogos.", "Team coordination, mentoring young players and communication during training and matches.")}</p>
  {tags(tuple(tr(*label) for label in INTERESTS))}
</div>"""
    contact = "".join([
        link(EMAIL, "mailto:" + EMAIL, "button outline"),
        link(PHONE, "tel:+351914594869", "button outline"),
        link("GitHub", GITHUB, "button outline"),
        link("LinkedIn", LINKEDIN, "button outline"),
    ])
    contact_intro = tr("Português (língua materna) · Inglês (avançado)", "Portuguese (native) · English (advanced)")

    return f"""<!doctype html>
<html lang="{lang_code}" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(DESCRIPTIONS[lang])}">
  <meta name="theme-color" content="#080d1e">
  <title>{escape(TITLE)}</title>
  <link rel="canonical" href="{canonical}">
  <link rel="alternate" hreflang="en" href="{BASE}">
  <link rel="alternate" hreflang="pt-PT" href="{BASE}pt.html">
  <link rel="alternate" hreflang="x-default" href="{BASE}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="José Machado">
  <meta property="og:title" content="{escape(TITLE)}">
  <meta property="og:description" content="{escape(DESCRIPTIONS[lang])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="{tr("pt_PT", "en_GB")}">
  <meta property="og:locale:alternate" content="{tr("en_GB", "pt_PT")}">
  <meta property="og:image" content="{BASE}assets/social-preview.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{tr("Fotografia de José Machado e título profissional", "José Machado’s portrait and professional title")}">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
  <script src="assets/theme-init.js"></script>
  <link rel="stylesheet" href="assets/site.css">
  <script src="assets/site.js" defer></script>
</head>
<body id="top">
  <a class="skip" href="#main">{tr("Saltar para o conteúdo", "Skip to content")}</a>
  <canvas id="particles-canvas" aria-hidden="true"></canvas>
  <header class="masthead">
    <div class="wrap nav-row">
      {link("José Machado", "#top", "brand")}
      <nav aria-label="{tr("Navegação principal", "Main navigation")}">{nav}</nav>
      <div class="nav-tools">
        {link(tr("EN", "PT"), other, "nav-control language", f' hreflang="{other_code}" lang="{other_code}" aria-label="{tr("English version", "Versão em português")}"')}
        <button type="button" class="nav-control" id="theme" data-light="{theme_label}" data-dark="{tr("Tema escuro", "Dark theme")}" hidden>{theme_label}</button>
      </div>
    </div>
  </header>
  <main class="wrap" id="main">
    <section class="hero" aria-labelledby="headline">
      <div class="hero-copy">
        <p class="hero-name">José Machado</p>
        <h1 id="headline">Junior Software Engineer</h1>
        <p class="hero-stack">{' · '.join(FEATURED_SKILLS)}</p>
        <p class="intro">{PROFILE[lang]}</p>
        <div class="actions hero-actions">
          {link(tr("Ver projetos", "View Projects"), "#projects", "button primary")}
          {link(tr("Descarregar CV", "Download CV"), "docs/cv.pdf", "button outline", ' download="Jose_Machado_CV.pdf"')}
          {link(tr("Contactar", "Contact Me"), "#contact", "button outline")}
        </div>
        <div class="socials">{link("GitHub", GITHUB, "text-link")}{link("LinkedIn", LINKEDIN, "text-link")}</div>
      </div>
      <div class="portrait"><img src="assets/profile.webp" width="640" height="640" alt="{tr("Retrato de José Machado", "Portrait of José Machado")}" fetchpriority="high"></div>
    </section>
    {section("projects", tr("Projetos em destaque", "Featured Projects"), '<div class="project-grid">' + projects + "</div>")}
    {section("experience", tr("Experiência profissional", "Professional Experience"), experience)}
    {section("skills", tr("Competências técnicas", "Technical Skills"), '<div class="skill-grid">' + skill_cards + "</div>")}
    {section("education", tr("Formação académica", "Education"), education)}
    {section("certificates", tr("Certificados e conferências", "Certifications & Conferences"), certificate_list, secondary=True)}
    {section("activities", tr("Atividades e interesses", "Activities & Interests"), activities, secondary=True)}
    {section("contact", tr("Contactos", "Contact"), f'<p class="contact-languages">{contact_intro}</p><div class="actions">{contact}</div>', secondary=True)}
  </main>
  <footer class="footer"><div class="wrap">© 2026 José Machado {link(tr("Voltar ao topo", "Back to top"), "#top", "text-link")}</div></footer>
</body>
</html>
"""


if __name__ == "__main__":
    for lang, name in enumerate(("pt.html", "index.html")):
        html = "\n".join(line.rstrip() for line in render(lang).splitlines()) + "\n"
        (ROOT / name).write_text(html, encoding="utf-8", newline="\n")
