import os
import json
import html

BASE = "https://kidsvalleybagless.in"
LASTMOD = "2026-12-17"
ADMISSION_FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeINlPgg5WLiTkklO3l50Mfpce0gF_gqNxlnwFGHYi9ZHEQMA/viewform?usp=sf_link"
CONTACT_FORM = "https://docs.google.com/forms/d/e/1FAIpQLScGDiSPAXHfHTGmutO4jYsiksDeKWh5_sOIIyIdIqp6tuB34g/viewform?usp=sf_link"

ORG_LD = {
    "@context": "https://schema.org",
    "@type": "EducationalOrganization",
    "@id": f"{BASE}/#organization",
    "name": "Kids Valley Bagless School",
    "url": f"{BASE}/",
    "logo": f"{BASE}/images/logo.png",
    "email": "kidsvalleybaglessschool@gmail.com",
    "telephone": ["+919009477166", "+919340030323"],
    "sameAs": [
        "https://www.facebook.com/KVBSCHOOL555/",
        "https://www.instagram.com/kidsvalleybaglessschool/",
        "https://www.youtube.com/@kidsvalleybaglessschoolsch5999",
    ],
}

WEBSITE_LD = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "@id": f"{BASE}/#website",
    "url": f"{BASE}/",
    "name": "Kids Valley Bagless School",
    "publisher": {"@id": f"{BASE}/#organization"},
}

GWALIOR_MAP_URL = "https://www.google.com/maps/search/?api=1&query=261+Suraj+Nagar+Sagartal+Chourah+Gwalior+Madhya+Pradesh"
BANMORE_MAP_URL = "https://www.google.com/maps/search/?api=1&query=Kids+Valley+Bagless+School+936V%2B5CF+Banmore+Madhya+Pradesh+476444"

GWALIOR_SCHOOL_LD = {
    "@context": "https://schema.org",
    "@type": "School",
    "@id": f"{BASE}/locations/gwalior/#school",
    "name": "Kids Valley Bagless School – Sagartal, Gwalior",
    "url": f"{BASE}/locations/gwalior/",
    "logo": f"{BASE}/images/logo.png",
    "hasMap": GWALIOR_MAP_URL,
    "telephone": ["+919009477166", "+919340030323"],
    "email": "kidsvalleybaglessschool@gmail.com",
    "parentOrganization": {"@id": f"{BASE}/#organization"},
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "261, Suraj Nagar, Sagartal Chourah, Sagartal",
        "addressLocality": "Gwalior",
        "addressRegion": "Madhya Pradesh",
        "addressCountry": "IN",
    },
}

BANMORE_SCHOOL_LD = {
    "@context": "https://schema.org",
    "@type": "School",
    "@id": f"{BASE}/locations/banmore/#school",
    "name": "Kids Valley Bagless School – Banmore, Morena",
    "url": f"{BASE}/locations/banmore/",
    "logo": f"{BASE}/images/logo.png",
    "hasMap": BANMORE_MAP_URL,
    "telephone": ["+919009477166", "+919340030323"],
    "email": "kidsvalleybaglessschool@gmail.com",
    "parentOrganization": {"@id": f"{BASE}/#organization"},
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "936V+5CF, Banmore",
        "addressLocality": "Banmore",
        "addressRegion": "Madhya Pradesh",
        "postalCode": "476444",
        "addressCountry": "IN",
    },
}

NAV_HTML = """
<div class="kv-topbar">
  <div class="kv-topbar-inner">
    <div class="kv-topbar-left">
      <span>261 - Suraj Nagar, Sagartal Chourah, Gwalior (M.P.)</span>
      <a href="tel:+919009477166" data-kv-event="click_call">+91 9009477166</a>
      <a href="mailto:kidsvalleybaglessschool@gmail.com">kidsvalleybaglessschool@gmail.com</a>
    </div>
    <div class="kv-topbar-right">
      <a href="https://www.facebook.com/KVBSCHOOL555/" target="_blank" rel="noopener noreferrer" aria-label="Facebook">Facebook</a>
      <a href="https://www.instagram.com/kidsvalleybaglessschool/" target="_blank" rel="noopener noreferrer" aria-label="Instagram">Instagram</a>
      <a href="https://www.youtube.com/@kidsvalleybaglessschoolsch5999" target="_blank" rel="noopener noreferrer" aria-label="YouTube">YouTube</a>
    </div>
  </div>
</div>
<header>
  <div class="header-container">
    <a class="logo" href="/" style="display:flex;align-items:center;gap:0.5rem">
      <img src="/images/logo.png" alt="Kids Valley Bagless School Logo" width="78" height="78" />
      <div class="kv-logo-text">
        <span class="kv-logo-title">Kids Valley Bagless School</span>
        <span class="kv-logo-sub">Gwalior / Morena</span>
      </div>
    </a>
    <nav aria-label="Main navigation">
      <ul>
        <li><a href="/">Home</a></li>
        <li><a href="/locations/">Branches</a></li>
        <li><a href="/play-school-in-gwalior/">Play School</a></li>
        <li><a href="/academics/curriculum">Curriculum</a></li>
        <li><a href="/admissions">Admissions</a></li>
        <li><a href="/contact">Contact Us</a></li>
      </ul>
    </nav>
  </div>
</header>
"""

FOOTER_HTML = f"""
<footer class="kv-footer">
  <svg class="kv-footer-wave" viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true">
    <defs>
      <linearGradient id="kvFootGrad" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#f59e0b" />
        <stop offset="55%" stop-color="#fbbf24" />
        <stop offset="100%" stop-color="#facc15" />
      </linearGradient>
    </defs>
    <path d="M0,36 C240,4 480,58 720,28 C960,0 1200,52 1440,22 L1440,60 L0,60 Z" fill="url(#kvFootGrad)" />
  </svg>
  <div class="kv-footer-inner">
    <div>
      <a class="kv-footer-logo-card" href="/">
        <img src="/images/logo.png" alt="Kids Valley Bagless School Logo" width="46" height="46" />
        <div>
          <div class="kv-footer-logo-name">Kids Valley Bagless School</div>
          <div class="kv-footer-logo-loc">Gwalior / Morena</div>
        </div>
      </a>
      <h3 class="kv-footer-heading">Kids Valley Bagless School</h3>
      <div class="kv-footer-contact-list">
        <div class="kv-footer-contact-item"><span>261 - Suraj Nagar, Sagartal Chourah, Sagartal, Gwalior, M.P., India</span></div>
        <div class="kv-footer-contact-item"><span><a href="tel:+919009477166" data-kv-event="click_call">+91 9009477166</a>, <a href="tel:+919340030323" data-kv-event="click_call">+91 9340030323</a></span></div>
        <div class="kv-footer-contact-item"><a href="mailto:kidsvalleybaglessschool@gmail.com">kidsvalleybaglessschool@gmail.com</a></div>
      </div>
    </div>
    <div>
      <h3 class="kv-footer-heading">Quick Links</h3>
      <div class="kv-footer-links-grid">
        <a class="kv-footer-link" href="/">Home</a>
        <a class="kv-footer-link" href="/locations/gwalior/">Gwalior Branch</a>
        <a class="kv-footer-link" href="/locations/banmore/">Banmore Branch</a>
        <a class="kv-footer-link" href="/play-school-in-gwalior/">Play School Gwalior</a>
        <a class="kv-footer-link" href="/bagless-education/">Bagless Education</a>
        <a class="kv-footer-link" href="/admissions">Admissions</a>
        <a class="kv-footer-link" href="/parent-faq/">Parent FAQs</a>
        <a class="kv-footer-link" href="/html-sitemap/">HTML Sitemap</a>
        <a class="kv-footer-link" href="/privacy-policy/">Privacy Policy</a>
        <a class="kv-footer-link" href="/terms-and-conditions/">Terms</a>
      </div>
    </div>
    <div class="kv-footer-form-card">
      <h3>Admission Enquiry</h3>
      <p style="color:#fef9c3;font-size:0.9rem;text-align:center;margin:0 0 1rem;">Connect with our school office for admissions, fee details, and campus visits.</p>
      <a class="kv-footer-submit" style="display:block;text-align:center;text-decoration:none" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open">Send an Admission Enquiry</a>
      <a class="kv-footer-submit" style="display:block;text-align:center;text-decoration:none;margin-top:0.6rem;background:#fef3c7" href="tel:+919009477166" data-kv-event="click_call">Call +91 9009477166</a>
    </div>
  </div>
  <div class="kv-footer-bottom">
    <div class="kv-footer-bottom-inner">
      <span>Copyright &copy; Kids Valley Bagless School, 2026. All rights reserved.</span>
      <span>Gwalior &amp; Banmore (Morena District), M.P.</span>
    </div>
  </div>
</footer>
<a class="kv-whatsapp-btn" href="https://wa.me/919340030323?text=Hello%20Kids%20Valley%20Bagless%20School%2C%20I%20would%20like%20to%20know%20more%20about%20admissions." target="_blank" rel="noopener noreferrer" data-kv-event="admission_enquiry_click">
  <span>WhatsApp</span>
</a>
<div class="kv-mobile-sticky-bar" role="region" aria-label="Quick school actions">
  <a href="tel:+919009477166" data-kv-event="click_call">Call Now</a>
  <a href="/locations/gwalior/" data-kv-event="click_directions">Branches</a>
  <a href="/admissions" data-kv-event="admission_enquiry_click">Enquire</a>
</div>
"""

COMMON_SCRIPT = """
<script>
(function () {
  var raf = 0;
  function updateScroll() {
    raf = 0;
    document.documentElement.style.setProperty("--kv-scroll", window.scrollY || window.pageYOffset || 0);
  }
  window.addEventListener("scroll", function () {
    if (!raf) raf = requestAnimationFrame(updateScroll);
  }, { passive: true });
  updateScroll();

  document.addEventListener("click", function (e) {
    var el = e.target && e.target.closest ? e.target.closest("[data-kv-event]") : null;
    if (!el) return;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({
      event: el.getAttribute("data-kv-event"),
      branch: el.getAttribute("data-kv-branch") || "general"
    });
  });
})();
</script>
"""


def render_page(path, title, desc, h1, lead, body_html, crumbs, indexable=True, extra_ld=None):
    canonical = f"{BASE}{path}"
    robots = "index, follow" if indexable else "noindex, follow"
    t_esc = html.escape(title, quote=True)
    d_esc = html.escape(desc, quote=True)

    webpage_ld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "url": canonical,
        "name": title,
        "description": desc,
        "isPartOf": {"@id": f"{BASE}/#website"},
    }
    bc_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": idx + 1, "name": cname, "item": f"{BASE}{cpath}"}
            for idx, (cname, cpath) in enumerate(crumbs)
        ],
    }
    graph = [ORG_LD, WEBSITE_LD, GWALIOR_SCHOOL_LD, BANMORE_SCHOOL_LD, webpage_ld, bc_ld]
    if extra_ld:
        graph.extend(extra_ld)

    crumbs_html = " / ".join(
        f'<a href="{cpath}">{html.escape(cname)}</a>' if idx < len(crumbs) - 1 else f"<span>{html.escape(cname)}</span>"
        for idx, (cname, cpath) in enumerate(crumbs)
    )

    draft_note = (
        '<div class="kv-draft-banner">Draft Notice: Banmore branch address, coordinates, timings, and map link are pending office confirmation. Call +91 9009477166 or +91 9340030323 for verified Banmore enquiries.</div>'
        if not indexable
        else ""
    )

    doc = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-K9PZ9C9L"></script>
    <script>
      window.dataLayer = window.dataLayer || [];
      function gtag(){{dataLayer.push(arguments);}}
      gtag('js', new Date());
    </script>
    <meta name="theme-color" content="#0B2D6B" />
    <meta name="author" content="Kids Valley Bagless School" />
    <meta name="robots" content="{robots}" />
    <title>{t_esc}</title>
    <meta name="description" content="{d_esc}" />
    <link rel="canonical" href="{canonical}" />
    <link rel="icon" href="/favicon.ico" sizes="any" />
    <link rel="shortcut icon" href="/favicon.ico" />
    <meta property="og:site_name" content="Kids Valley Bagless School" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{t_esc}" />
    <meta property="og:description" content="{d_esc}" />
    <meta property="og:image" content="{BASE}/images/og-image.png" />
    <meta property="og:image:secure_url" content="{BASE}/images/og-image.png" />
    <meta property="og:image:type" content="image/png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{t_esc}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{t_esc}" />
    <meta name="twitter:description" content="{d_esc}" />
    <meta name="twitter:image" content="{BASE}/images/og-image.png" />
    <meta name="twitter:image:alt" content="{t_esc}" />
    <script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>
    <link rel="stylesheet" crossorigin href="/assets/index-CWFk4JKf.css" />
    <link rel="stylesheet" href="/assets/blue-home.css" />
  </head>
  <body>
    {NAV_HTML}
    <main class="kv-seo-wrap">
      <section class="kv-seo-hero">
        <div class="kv-seo-container">
          <nav class="kv-breadcrumbs" aria-label="Breadcrumb">{crumbs_html}</nav>
          <h1>{html.escape(h1)}</h1>
          <p class="kv-seo-lead">{html.escape(lead)}</p>
          {draft_note}
          <div class="kv-btn-row">
            <a class="kv-btn-primary" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open">Enquire About Admission</a>
            <a class="kv-btn-outline" href="tel:+919009477166" data-kv-event="click_call">Call School Office</a>
            <a class="kv-btn-outline" href="/locations/">Explore Our Branches</a>
          </div>
        </div>
      </section>
      {body_html}
    </main>
    {FOOTER_HTML}
    {COMMON_SCRIPT}
  </body>
</html>
"""
    out_file = os.path.join("dist", path.strip("/"), "index.html")
    os.makedirs(os.path.dirname(out_file), exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(doc)
    return {"path": path, "indexable": indexable, "title": title, "file": out_file}


PAGES = []

# 1. /locations/
PAGES.append(render_page(
    "/locations/",
    "School Branches in Gwalior & Banmore | Kids Valley Bagless",
    "Explore Kids Valley Bagless School branches in Sagartal, Gwalior and Banmore, Morena district. Find campus details, programmes and admission enquiry links.",
    "Our School Branches in Gwalior and Banmore",
    "Families exploring play schools and primary classes near Sagartal in Gwalior or Banmore in Morena district can choose their preferred branch below.",
    f"""
    <section class="kv-seo-section">
      <div class="kv-seo-container">
        <h2>Looking for a Play School Near You?</h2>
        <p>Kids Valley Bagless School serves families across two confirmed locations: Sagartal in Gwalior and Banmore in Morena district, Madhya Pradesh. Select your preferred branch below to view verified details and plan a school visit.</p>
        <div class="kv-seo-grid-2" style="margin-top:1.5rem">
          <div class="kv-seo-card">
            <img src="/images/seo/kids-valley-school-sagartal-gwalior.webp" alt="Students at Kids Valley Bagless School Sagartal Gwalior" width="960" height="640" loading="lazy" />
            <h3>Kids Valley Bagless School – Sagartal, Gwalior</h3>
            <p><strong>Address:</strong> 261, Suraj Nagar, Sagartal Chourah, Sagartal, Gwalior, M.P.</p>
            <p><strong>Classes:</strong> Play Group, Nursery, KG 1, KG 2, and Class 1 to Class 8</p>
            <p><strong>Phone:</strong> <a href="tel:+919009477166" data-kv-event="click_call" data-kv-branch="gwalior">+91 9009477166</a></p>
            <div class="kv-btn-row">
              <a class="kv-btn-primary" href="/locations/gwalior/" data-kv-event="gwalior_branch_view" data-kv-branch="gwalior">Explore Gwalior Branch</a>
              <a class="kv-btn-outline" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open" data-kv-branch="gwalior">Admission Enquiry</a>
            </div>
          </div>
          <div class="kv-seo-card">
            <img src="/images/seo/play-school-classroom-gwalior.webp" alt="Activity-based learning at Kids Valley Bagless School" width="800" height="533" loading="lazy" />
            <h3>Kids Valley Bagless School – Banmore, Morena District</h3>
            <p><strong>Address:</strong> 936V+5CF, Banmore, Morena District, Madhya Pradesh 476444</p>
            <p><strong>Office Enquiry:</strong> <a href="tel:+919340030323" data-kv-event="click_call" data-kv-branch="banmore">+91 9340030323</a></p>
            <div class="kv-btn-row">
              <a class="kv-btn-primary" href="/locations/banmore/" data-kv-event="banmore_branch_view" data-kv-branch="banmore">Explore Banmore Branch</a>
              <a class="kv-btn-outline" href="{BANMORE_MAP_URL}" target="_blank" rel="noopener noreferrer" data-kv-event="click_directions" data-kv-branch="banmore">Get Directions</a>
              <a class="kv-btn-outline" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open" data-kv-branch="banmore">Admission Enquiry</a>
            </div>
          </div>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Branches", "/locations/")],
    indexable=True,
))

# 2. /locations/gwalior/
GWALIOR_FAQ_LD = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {
            "@type": "Question",
            "name": "Where is Kids Valley Bagless School located in Gwalior?",
            "acceptedAnswer": {"@type": "Answer", "text": "The Gwalior campus is located at 261, Suraj Nagar, Sagartal Chourah, Sagartal, Gwalior, Madhya Pradesh, India."},
        },
        {
            "@type": "Question",
            "name": "Which classes are offered at the Sagartal, Gwalior branch?",
            "acceptedAnswer": {"@type": "Answer", "text": "Admissions are open for Play Group, Nursery, KG 1, KG 2, and Class 1 to Class 8."},
        },
        {
            "@type": "Question",
            "name": "What are the office hours for the Gwalior campus?",
            "acceptedAnswer": {"@type": "Answer", "text": "Monday to Friday 8:00 AM to 2:00 PM and Saturday 8:00 AM to 12:00 PM."},
        },
    ],
}
PAGES.append(render_page(
    "/locations/gwalior/",
    "Kids Valley Bagless School in Sagartal, Gwalior",
    "Visit Kids Valley Bagless School at 261, Suraj Nagar, Sagartal Chourah, Gwalior. Explore Play Group to Class 8, bagless learning, facilities and admissions.",
    "Kids Valley Bagless School – Sagartal, Gwalior",
    "Located at 261, Suraj Nagar, Sagartal Chourah in Sagartal, Gwalior, our campus offers bagless, activity-based education from Play Group to Class 8.",
    f"""
    <section class="kv-seo-section">
      <div class="kv-seo-container kv-seo-grid-2">
        <div>
          <h2>About Our Gwalior Branch</h2>
          <p>Kids Valley Bagless School in Sagartal, Gwalior serves families in Suraj Nagar, Sagartal Chauraha, and nearby Gwalior neighbourhoods. Children learn through hands-on classroom materials, practical activities, and personal attention without heavy school bags.</p>
          <h2>Educational Programmes</h2>
          <ul class="kv-seo-list">
            <li><a href="/play-school-in-gwalior/">Play School in Sagartal, Gwalior</a> (Play Group, Nursery, KG 1, KG 2)</li>
            <li><a href="/primary-school/">Primary &amp; Middle School</a> (Class 1 to Class 8)</li>
            <li><a href="/bagless-education/">Bagless &amp; Activity-Based Learning System</a></li>
          </ul>
          <h2>School Facilities &amp; Activities</h2>
          <ul class="kv-seo-list">
            <li>Smart technology-enabled classrooms and activity spaces</li>
            <li>Regular doctor health check-up camps</li>
            <li>Weekly cultural, art, and sports activities plus educational tours</li>
          </ul>
        </div>
        <div class="kv-seo-card">
          <img src="/images/seo/kids-valley-school-sagartal-gwalior.webp" alt="Kids Valley Bagless School campus in Sagartal Gwalior" width="960" height="640" loading="lazy" />
          <h3>Visit &amp; Contact – Sagartal, Gwalior</h3>
          <p><strong>Address:</strong> 261, Suraj Nagar, Sagartal Chourah, Sagartal, Gwalior, Madhya Pradesh, India</p>
          <p><strong>Nearby Landmark:</strong> Sagartal Chourah (Sagartal Road), Suraj Nagar</p>
          <p><strong>Office Timings:</strong> Mon–Fri 8:00 AM – 2:00 PM | Sat 8:00 AM – 12:00 PM</p>
          <p><strong>Phone:</strong> <a href="tel:+919009477166" data-kv-event="click_call" data-kv-branch="gwalior">+91 9009477166</a> | <a href="tel:+919340030323" data-kv-event="click_call" data-kv-branch="gwalior">+91 9340030323</a></p>
          <div class="kv-btn-row">
            <a class="kv-btn-primary" href="/nursery-admission-gwalior/">Nursery Admission in Gwalior</a>
            <a class="kv-btn-outline" href="/academics/activities">View Our School Activities</a>
          </div>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Branches", "/locations/"), ("Sagartal, Gwalior", "/locations/gwalior/")],
    indexable=True,
    extra_ld=[GWALIOR_FAQ_LD],
))

# 3. /locations/banmore/ (Published with verified Plus Code 936V+5CF & PIN 476444)
PAGES.append(render_page(
    "/locations/banmore/",
    "Kids Valley Bagless School in Banmore, Morena MP",
    "Visit Kids Valley Bagless School at 936V+5CF, Banmore, Madhya Pradesh 476444 (Morena district). Explore Play Group to Class 8, bagless learning and admissions.",
    "Kids Valley Bagless School – Banmore, Morena",
    "Located at 936V+5CF, Banmore, Madhya Pradesh 476444 (Morena district), offering joyful bagless learning and early childhood education.",
    f"""
    <section class="kv-seo-section">
      <div class="kv-seo-container kv-seo-grid-2">
        <div>
          <h2>Introduction to Our Banmore Branch</h2>
          <p>Kids Valley Bagless School extends its child-friendly, activity-based learning philosophy to families in Banmore, Morena district (distinct from Morena city). Parents looking for a play school, nursery, or primary classes in Banmore can visit our campus or contact our admissions desk.</p>
          <h2>Programmes &amp; Teaching Approach</h2>
          <ul class="kv-seo-list">
            <li><a href="/play-school-in-banmore/">Play School in Banmore</a> (Early Years &amp; Preschool)</li>
            <li><a href="/nursery-admission-banmore/">Nursery Admission in Banmore</a></li>
            <li><a href="/bagless-education/">Understand Bagless Education</a></li>
          </ul>
        </div>
        <div class="kv-seo-card">
          <h3>Visit &amp; Contact – Banmore, Morena</h3>
          <p><strong>Address:</strong> Kids Valley Bagless School, 936V+5CF, Banmore, Madhya Pradesh 476444</p>
          <p><strong>District:</strong> Banmore, Morena District, M.P. (PIN 476444)</p>
          <p><strong>Telephone:</strong> <a href="tel:+919009477166" data-kv-event="click_call" data-kv-branch="banmore">+91 9009477166</a> | <a href="tel:+919340030323" data-kv-event="click_call" data-kv-branch="banmore">+91 9340030323</a></p>
          <p><strong>Email:</strong> <a href="mailto:kidsvalleybaglessschool@gmail.com">kidsvalleybaglessschool@gmail.com</a></p>
          <div class="kv-btn-row">
            <a class="kv-btn-primary" href="{BANMORE_MAP_URL}" target="_blank" rel="noopener noreferrer" data-kv-event="click_directions" data-kv-branch="banmore">Get Directions (Google Maps)</a>
            <a class="kv-btn-outline" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open" data-kv-branch="banmore">Send an Admission Enquiry</a>
            <a class="kv-btn-outline" href="/locations/gwalior/">Explore Our Gwalior Campus</a>
          </div>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Branches", "/locations/"), ("Banmore, Morena", "/locations/banmore/")],
    indexable=True,
))

# 4. /play-school-in-gwalior/
PLAY_SCHOOL_BODY = f"""
<section class="kv-seo-section">
  <div class="kv-seo-container">
    <h2>A Welcoming Start to Early Education</h2>
    <p>Starting school is an important milestone for young children and parents. At Kids Valley Bagless School, early education focuses on curiosity, emotional comfort, social confidence, and joyful discovery.</p>
    <h2>Our Playgroup and Preschool Programmes</h2>
    <div class="kv-seo-grid-3" style="margin-top:1rem">
      <div class="kv-seo-card"><h3>Play Group</h3><p>Gentle transition into group play, sensory exploration, rhymes, and social interaction.</p></div>
      <div class="kv-seo-card"><h3>Nursery</h3><p>Early phonics, number sense, storytelling, fine-motor crafts, and guided discovery.</p></div>
      <div class="kv-seo-card"><h3>Kindergarten (KG 1 &amp; KG 2)</h3><p>Structured readiness for reading, writing, numeracy, and practical classroom projects.</p></div>
    </div>
    <h2 style="margin-top:2rem">How Children Learn Through Activities</h2>
    <p>Children learn by doing—using classroom kits, art, music, role-play, and outdoor games instead of rote memorisation or heavy backpacks. See <a href="/bagless-education/">how bagless education works</a>.</p>
    <h2>Classroom Environment and Facilities</h2>
    <p>Bright, child-safe classrooms, smart learning boards, and regular <a href="/school-facilities/">health check-up camps and campus facilities</a> support holistic growth.</p>
    <h2>Daily Activities for Young Children</h2>
    <p>Each day blends morning assembly, interactive learning blocks, creative activity periods, and nutritious snack breaks. View our <a href="/about/student-life">student life and daily routine</a>.</p>
    <h2>Playgroup and Nursery Age Requirements</h2>
    <p>Contact the admissions desk to confirm the current session cut-off date for Play Group, Nursery, KG 1, and KG 2.</p>
    <h2>Admission Process and Required Documents</h2>
    <p>Keep the child's birth certificate, passport-size photographs, and parent ID ready. View full steps on our <a href="/admissions">Admissions page</a>.</p>
    <h2>School Fees and Enquiry</h2>
    <p>Request the latest class-wise fee sheet directly from the school office or visit <a href="/fee-structure/">School Fee Structure</a>.</p>
    <h2>How to Reach Our School</h2>
    <p>Sagartal Campus: 261, Suraj Nagar, Sagartal Chourah, Sagartal, Gwalior. Call <a href="tel:+919009477166" data-kv-event="click_call">+91 9009477166</a>.</p>
    <h2>Frequently Asked Questions</h2>
    <p>Browse answers to common parent questions on our <a href="/parent-faq/">Parent FAQ page</a>.</p>
    <h2>Schedule a School Visit</h2>
    <p>Meet our teachers and tour the classrooms in person before applying.</p>
    <div class="kv-btn-row">
      <a class="kv-btn-primary" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open">Schedule a Campus Visit</a>
      <a class="kv-btn-outline" href="/nursery-admission-gwalior/">Nursery Admission Requirements</a>
    </div>
  </div>
</section>
"""
PAGES.append(render_page(
    "/play-school-in-gwalior/",
    "Play School in Sagartal, Gwalior | Kids Valley School",
    "Explore Play Group, Nursery and Kindergarten at Kids Valley Bagless School in Sagartal, Gwalior. Activity-based early learning and campus visit details.",
    "Play School in Sagartal, Gwalior",
    "Play Group, Nursery, and Kindergarten programmes designed around joyful, activity-based, bagless early learning in Sagartal, Gwalior.",
    PLAY_SCHOOL_BODY,
    [("Home", "/"), ("Play School in Gwalior", "/play-school-in-gwalior/")],
    indexable=True,
))

# 5. /play-school-in-banmore/ (Published)
PAGES.append(render_page(
    "/play-school-in-banmore/",
    "Play School in Banmore, Morena | Kids Valley School",
    "Explore Play Group, Nursery and Preschool programmes at Kids Valley Bagless School, 936V+5CF, Banmore, Madhya Pradesh 476444.",
    "Play School in Banmore, Morena District",
    "Early childhood education for Play Group, Nursery, and Kindergarten families at 936V+5CF, Banmore, Madhya Pradesh 476444.",
    PLAY_SCHOOL_BODY,
    [("Home", "/"), ("Banmore", "/locations/banmore/"), ("Play School in Banmore", "/play-school-in-banmore/")],
    indexable=True,
))

# 6. /nursery-admission-gwalior/
PAGES.append(render_page(
    "/nursery-admission-gwalior/",
    "Nursery Admission in Gwalior | Kids Valley Bagless School",
    "Check Nursery, Play Group and KG admission steps, required documents and enquiry options at Kids Valley Bagless School in Sagartal, Gwalior.",
    "Nursery & Play Group Admission in Gwalior",
    "Step-by-step guidance for parents applying to Play Group, Nursery, KG 1, KG 2, and Class 1 in Sagartal, Gwalior.",
    f"""
    <section class="kv-seo-section">
      <div class="kv-seo-container">
        <h2 id="eligibility">What is the Age Requirement for Nursery in Gwalior?</h2>
        <p>Please confirm the exact session age cut-off with our Gwalior school office for Play Group, Nursery, KG 1, KG 2, and Class 1.</p>
        <h2>Which Documents Should I Bring?</h2>
        <ul class="kv-seo-list">
          <li>Child's Birth Certificate (copy)</li>
          <li>Recent passport-size photographs of the student and parents</li>
          <li>Address &amp; identity proof of parents/guardian</li>
          <li>Previous school record / Transfer Certificate (for Class 1 and above)</li>
        </ul>
        <h2 id="fees">What Do the School Fees Cover?</h2>
        <p>Request the current fee sheet directly from our office so you receive accurate, up-to-date class-wise details.</p>
        <div class="kv-btn-row">
          <a class="kv-btn-primary" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open">Send an Admission Enquiry</a>
          <a class="kv-btn-outline" href="/fee-structure/" data-kv-event="fee_enquiry_click">Request the Current Fee Sheet</a>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Admissions", "/admissions"), ("Nursery Admission Gwalior", "/nursery-admission-gwalior/")],
    indexable=True,
))

# 7. /nursery-admission-banmore/ (Published)
PAGES.append(render_page(
    "/nursery-admission-banmore/",
    "Nursery Admission in Banmore | Kids Valley Bagless School",
    "Nursery and Play Group admission enquiry information for Kids Valley Bagless School, 936V+5CF, Banmore, Madhya Pradesh 476444.",
    "Nursery Admission in Banmore, Morena District",
    "Enquire about Nursery, Play Group, and Kindergarten admission dates and requirements at 936V+5CF, Banmore, Madhya Pradesh 476444.",
    f"""
    <section class="kv-seo-section">
      <div class="kv-seo-container">
        <h2>Admission Enquiry for Banmore Branch</h2>
        <p>Parents in Banmore (936V+5CF, Banmore, Madhya Pradesh 476444) can contact +91 9009477166 or +91 9340030323 to confirm current session dates, documents, and seat availability.</p>
        <div class="kv-btn-row">
          <a class="kv-btn-primary" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="admission_form_open" data-kv-branch="banmore">Send an Admission Enquiry</a>
          <a class="kv-btn-outline" href="{BANMORE_MAP_URL}" target="_blank" rel="noopener noreferrer" data-kv-event="click_directions" data-kv-branch="banmore">Get Directions</a>
          <a class="kv-btn-outline" href="/locations/banmore/">Back to Banmore Branch</a>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Banmore", "/locations/banmore/"), ("Nursery Admission Banmore", "/nursery-admission-banmore/")],
    indexable=True,
))

# 8. /primary-school/
PAGES.append(render_page(
    "/primary-school/",
    "Primary & Middle School (Class 1–8) | Kids Valley Gwalior",
    "Explore Class 1 to Class 8 primary and middle school academics at Kids Valley Bagless School in Gwalior with practical, stress-free learning.",
    "Primary and Middle School (Class 1 to Class 8)",
    "Building strong conceptual foundations in Languages, Mathematics, Science, and Social Studies without the burden of heavy school bags.",
    """
    <section class="kv-seo-section">
      <div class="kv-seo-container kv-seo-grid-2">
        <div class="kv-seo-card">
          <h3>Primary Classes (Class 1 to Class 5)</h3>
          <p>Focus on foundational literacy, numeracy, environmental awareness, and project-based classroom exercises.</p>
        </div>
        <div class="kv-seo-card">
          <h3>Middle School (Class 6 to Class 8)</h3>
          <p>Deeper conceptual understanding in Science, Mathematics, Languages, and digital skills using smart classrooms and guided assessments.</p>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Academics", "/academics/curriculum"), ("Primary School", "/primary-school/")],
    indexable=True,
))

# 9. /bagless-education/
PAGES.append(render_page(
    "/bagless-education/",
    "What Is Bagless Education? | Kids Valley Bagless School",
    "Understand how bagless, activity-based education works at Kids Valley Bagless School in Gwalior—classroom materials, practical learning and assessment.",
    "How Bagless Education Works at Kids Valley",
    "Our bagless system replaces heavy daily backpacks with organised classroom materials, hands-on experiments, and interactive teacher guidance.",
    """
    <section class="kv-seo-section">
      <div class="kv-seo-container kv-seo-grid-3">
        <div class="kv-seo-card"><h3>Classroom Materials</h3><p>Core learning kits and workbooks stay organised in school, reducing physical strain on growing children.</p></div>
        <div class="kv-seo-card"><h3>Practical Learning</h3><p>Concepts are taught through demonstrations, group projects, nature walks, and educational trips.</p></div>
        <div class="kv-seo-card"><h3>Continuous Assessment</h3><p>Teachers track understanding through classroom participation, activities, and periodic parent updates.</p></div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Bagless Education", "/bagless-education/")],
    indexable=True,
))

# 10. /fee-structure/
PAGES.append(render_page(
    "/fee-structure/",
    "School Fee Structure & Enquiry | Kids Valley Bagless School",
    "Request current class-wise fee details for Play Group to Class 8 at Kids Valley Bagless School in Gwalior and Banmore.",
    "School Fee Structure & Enquiry",
    "Fee categories cover admission registration, tuition, and school activities. Contact our office for the verified current-session fee sheet.",
    f"""
    <section class="kv-seo-section">
      <div class="kv-seo-container">
        <h2>Request Verified Fee Details</h2>
        <p>Because fee schedules are updated by academic session and grade level (Play Group through Class 8), please request the official fee sheet directly from our admissions office.</p>
        <div class="kv-btn-row">
          <a class="kv-btn-primary" href="{ADMISSION_FORM}" target="_blank" rel="noopener noreferrer" data-kv-event="fee_enquiry_click">Request the Current Fee Sheet</a>
          <a class="kv-btn-outline" href="tel:+919009477166" data-kv-event="click_call">Call +91 9009477166</a>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Fee Structure", "/fee-structure/")],
    indexable=True,
))

# 11. /parent-faq/
PAGES.append(render_page(
    "/parent-faq/",
    "Parent Frequently Asked Questions | Kids Valley Bagless School",
    "Answers to common parent questions on age criteria, school timings, bagless learning, health camps and admissions at Kids Valley Bagless School.",
    "Parent Frequently Asked Questions",
    "Clear answers for parents exploring Play Group, Nursery, Kindergarten, and Class 1–8 admissions.",
    """
    <section class="kv-seo-section">
      <div class="kv-seo-container kv-seo-grid-2">
        <div class="kv-seo-card"><h3>What age can my child enroll?</h3><p>Admissions are open from Play Group through Class 8. Contact the office to confirm the current session age cut-off.</p></div>
        <div class="kv-seo-card"><h3>What are the school timings?</h3><p>Monday to Friday: 8:00 AM – 2:00 PM; Saturday: 8:00 AM – 12:00 PM.</p></div>
        <div class="kv-seo-card"><h3>How does bagless learning work?</h3><p>Students learn through hands-on classroom activities and keep heavy books at school rather than carrying them daily.</p></div>
        <div class="kv-seo-card"><h3>How can I apply for admission?</h3><p>Submit an online admission enquiry or visit our campus at 261, Suraj Nagar, Sagartal Chourah, Gwalior.</p></div>
      </div>
    </section>
    """,
    [("Home", "/"), ("Parent FAQ", "/parent-faq/")],
    indexable=True,
    extra_ld=[GWALIOR_FAQ_LD],
))

# 12. /school-facilities/
PAGES.append(render_page(
    "/school-facilities/",
    "School Facilities & Campus Care | Kids Valley Bagless School",
    "Explore verified facilities at Kids Valley Bagless School: smart classrooms, activity spaces, regular health check-up camps and educational tours.",
    "Verified School Facilities & Campus Care",
    "Safe, child-friendly learning spaces designed to support both academic curiosity and student well-being.",
    """
    <section class="kv-seo-section">
      <div class="kv-seo-container kv-seo-grid-2">
        <div class="kv-seo-card">
          <img src="/images/seo/activity-based-learning-classroom.webp" alt="Students on an educational field trip with Kids Valley Bagless School" width="800" height="533" loading="lazy" />
          <h3>Smart Classrooms &amp; Activity Learning</h3>
          <p>Modern visual classrooms paired with hands-on activity sessions and educational trips.</p>
        </div>
        <div class="kv-seo-card">
          <img src="/images/seo/kids-valley-health-camp-gwalior.webp" alt="Doctor health checkup camp at Kids Valley Bagless School" width="800" height="533" loading="lazy" />
          <h3>Regular Health Check-up Camps</h3>
          <p>Periodic doctor check-up camps and attentive supervision across a caring campus environment.</p>
        </div>
      </div>
    </section>
    """,
    [("Home", "/"), ("School Facilities", "/school-facilities/")],
    indexable=True,
))

# 13. /privacy-policy/
PAGES.append(render_page(
    "/privacy-policy/",
    "Privacy Policy | Kids Valley Bagless School",
    "Read how Kids Valley Bagless School handles parent enquiry details, website analytics and student photograph privacy.",
    "Privacy Policy",
    "We respect family privacy and collect only essential contact information needed to respond to admission and campus visit enquiries.",
    """
    <section class="kv-seo-section">
      <div class="kv-seo-container">
        <h2>Enquiry Information</h2>
        <p>When parents submit an admission or contact enquiry via our linked Google Forms or call our office, details such as parent name, phone number, and student grade interest are used solely by the school office to respond to the enquiry.</p>
        <h2>Analytics &amp; Personal Data</h2>
        <p>Website analytics events track button interactions (such as call clicks or enquiry opens) without transmitting parent names, child names, or phone numbers.</p>
      </div>
    </section>
    """,
    [("Home", "/"), ("Privacy Policy", "/privacy-policy/")],
    indexable=True,
))

# 14. /terms-and-conditions/
PAGES.append(render_page(
    "/terms-and-conditions/",
    "Terms and Conditions | Kids Valley Bagless School",
    "Terms of use for the official Kids Valley Bagless School website, admission enquiries and school information.",
    "Terms and Conditions",
    "Information on this website is provided for parents and families exploring Kids Valley Bagless School in Gwalior and Banmore.",
    """
    <section class="kv-seo-section">
      <div class="kv-seo-container">
        <h2>Admission Enquiries</h2>
        <p>Submitting an online enquiry form does not constitute confirmed admission. Final admission is subject to document verification, age eligibility, and seat availability confirmed by the school office.</p>
        <h2>Contact for Official Verification</h2>
        <p>For official fee schedules, session dates, and branch details, contact +91 9009477166 or kidsvalleybaglessschool@gmail.com.</p>
      </div>
    </section>
    """,
    [("Home", "/"), ("Terms & Conditions", "/terms-and-conditions/")],
    indexable=True,
))

# 15. /blog/ + 15 draft articles
BLOG_TOPICS = [
    ("how-to-choose-a-play-school-in-gwalior", "How to Choose a Play School in Gwalior", "Early Childhood Education"),
    ("right-age-for-play-school", "What Is the Right Age for Play School?", "School Admissions"),
    ("nursery-admission-in-gwalior-parent-guide", "Nursery Admission in Gwalior: A Parent's Guide", "Gwalior Education"),
    ("how-to-choose-a-school-in-banmore-morena", "How to Choose a School in Banmore, Morena", "Banmore Education"),
    ("what-is-bagless-education", "What Is Bagless Education and How Does It Work?", "Bagless Education"),
    ("play-school-vs-preschool-vs-kindergarten", "Play School vs Preschool vs Kindergarten", "Early Childhood Education"),
    ("documents-required-for-nursery-admission", "Documents Required for Nursery Admission", "School Admissions"),
    ("questions-parents-should-ask-during-school-visit", "Questions Parents Should Ask During a School Visit", "Parenting Guidance"),
    ("activity-based-learning-for-preschool-children", "Activity-Based Learning for Preschool Children", "School Activities"),
    ("how-to-prepare-child-for-first-day-of-school", "How to Prepare Your Child for the First Day of School", "Parenting Guidance"),
    ("how-to-find-a-school-near-your-home", "How to Find a School Near Your Home", "School Admissions"),
    ("understanding-school-fees-and-admission-charges", "Understanding School Fees and Admission Charges", "School Admissions"),
    ("how-parents-can-support-early-childhood-learning", "How Parents Can Support Early Childhood Learning", "Parenting Guidance"),
    ("choosing-a-primary-school-in-gwalior", "Choosing a Primary School in Gwalior", "Gwalior Education"),
    ("benefits-and-limitations-of-bagless-education", "Benefits and Limitations of Bagless Education", "Bagless Education"),
]

blog_cards = "".join(
    f'<div class="kv-seo-card"><h3><a href="/blog/{slug}/" style="color:var(--kv-navy);text-decoration:none">{html.escape(title)}</a></h3><p><strong>Category:</strong> {html.escape(cat)} (Draft)</p><a class="kv-card-link" href="/blog/{slug}/">Read Draft &rarr;</a></div>'
    for slug, title, cat in BLOG_TOPICS
)
PAGES.append(render_page(
    "/blog/",
    "Parenting & School Guidance Blog | Kids Valley Bagless",
    "Guides for parents on play school selection, nursery admissions, bagless education and early childhood learning in Gwalior and Banmore.",
    "Parenting Guidance & School Blog",
    "Helpful guides on early childhood learning, bagless education, and school admissions for parents in Gwalior and Banmore.",
    f'<section class="kv-seo-section"><div class="kv-seo-container kv-seo-grid-3">{blog_cards}</div></section>',
    [("Home", "/"), ("Blog", "/blog/")],
    indexable=True,
))

for slug, title, cat in BLOG_TOPICS:
    bpath = f"/blog/{slug}/"
    blog_ld = [{
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": title,
        "datePublished": LASTMOD,
        "dateModified": LASTMOD,
        "author": {"@id": f"{BASE}/#organization"},
        "publisher": {"@id": f"{BASE}/#organization"},
        "mainEntityOfPage": f"{BASE}{bpath}",
    }]
    PAGES.append(render_page(
        bpath,
        f"{title} | Kids Valley Blog",
        f"{title} — parent guidance from Kids Valley Bagless School on {cat.lower()}.",
        title,
        f"Category: {cat}. Practical parent guidance from Kids Valley Bagless School.",
        f"""
        <section class="kv-seo-section">
          <div class="kv-seo-container">
            <h2>Overview</h2>
            <p>This draft guide covers {html.escape(title.lower())} for parents exploring early childhood and primary schooling in Gwalior and Banmore, Morena district.</p>
            <h2>Key Considerations for Parents</h2>
            <ul class="kv-seo-list">
              <li>Look for hands-on, stress-free classroom learning (<a href="/bagless-education/">explore bagless education</a>).</li>
              <li>Visit the campus in person (<a href="/locations/gwalior/">Sagartal, Gwalior campus</a> or <a href="/locations/">view branches</a>).</li>
              <li>Review <a href="/nursery-admission-gwalior/">nursery admission requirements</a> and <a href="/parent-faq/">parent FAQs</a>.</li>
            </ul>
          </div>
        </section>
        """,
        [("Home", "/"), ("Blog", "/blog/"), (title, bpath)],
        indexable=False,
        extra_ld=blog_ld,
    ))

# 16. /html-sitemap/
CORE_PUBLISHED = [
    ("/", "Homepage"),
    ("/about/vision", "Our Vision"),
    ("/about/director", "Director's Message"),
    ("/about/student-life", "Student Life"),
    ("/academics/curriculum", "Curriculum"),
    ("/academics/activities", "School Activities"),
    ("/gallery", "Photo Gallery"),
    ("/admissions", "Admissions"),
    ("/contact", "Contact Us"),
]
all_pub_links = CORE_PUBLISHED + [(p["path"], p["title"]) for p in PAGES if p["indexable"]]
sitemap_list_html = "".join(f'<li><a href="{u}">{html.escape(label)}</a> (<code>{u}</code>)</li>' for u, label in all_pub_links)
PAGES.append(render_page(
    "/html-sitemap/",
    "HTML Sitemap | Kids Valley Bagless School",
    "Browse all published pages on the Kids Valley Bagless School website including branches, programmes, admissions and parent resources.",
    "Website Sitemap",
    "Directory of all published pages on Kids Valley Bagless School.",
    f'<section class="kv-seo-section"><div class="kv-seo-container"><ul class="kv-seo-list">{sitemap_list_html}</ul></div></section>',
    [("Home", "/"), ("HTML Sitemap", "/html-sitemap/")],
    indexable=True,
))

# Update sitemap.xml with ONLY indexable, canonical, HTTP 200 pages
sitemap_urls = [u for u, _ in all_pub_links]
sitemap_xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in sitemap_urls:
    sitemap_xml.append(f"  <url>\n    <loc>{BASE}{u}</loc>\n    <lastmod>{LASTMOD}</lastmod>\n  </url>")
sitemap_xml.append("</urlset>\n")
with open("dist/sitemap.xml", "w", encoding="utf-8") as f:
    f.write("\n".join(sitemap_xml))

# Generate rss.xml
rss_items = [
    f"    <item>\n      <title>{html.escape(title)}</title>\n      <link>{BASE}/blog/{slug}/</link>\n      <guid>{BASE}/blog/{slug}/</guid>\n      <pubDate>Thu, 17 Dec 2026 00:00:00 +0530</pubDate>\n    </item>"
    for slug, title, _ in BLOG_TOPICS
]
rss_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>Kids Valley Bagless School Blog</title>
    <link>{BASE}/blog/</link>
    <description>Parenting guidance, bagless education and school admission guides from Kids Valley Bagless School.</description>
{chr(10).join(rss_items)}
  </channel>
</rss>
"""
with open("dist/rss.xml", "w", encoding="utf-8") as f:
    f.write(rss_xml)

print(f"Generated {len(PAGES)} SEO pages, updated sitemap.xml ({len(sitemap_urls)} URLs), and created rss.xml.")
