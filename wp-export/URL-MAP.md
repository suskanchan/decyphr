# URL MAP: decyphr.com (WordPress) to Astro

Rule: every legacy path is kept exactly, with trailing slash. Posts at `/<slug>/`, services at `/service/<slug>/`. Source = which export holds the full text.

| # | Legacy path | Type | Template to use | Content source | Words (live) | SEO meta on live page | Notes |
|---|---|---|---|---|---|---|---|
| 1 | `/` | page | Home template | XML (Elementor) + live check | 301 | yes | no h1 on live page; add one |
| 2 | `/blog/` | page | Insights index | XML (post_content) | 259 | yes |  |
| 3 | `/services/` | page | Services index | XML (Elementor) + live check | 185 | yes | live scrape misses hidden tab/accordion text; XML is complete |
| 4 | `/about-us/` | page | About template | XML (Elementor) + live check | 381 | yes |  |
| 5 | `/contact-us/` | page | Contact template | XML (Elementor) + live check | 28 | no |  |
| 6 | `/our-team/` | page | About template (team section) or standalone PageHero + people grid | XML (Elementor) + live check | 90 | no | live scrape misses hidden tab/accordion text; XML is complete |
| 7 | `/careers/` | page | Careers template | XML (Elementor) + live check | 333 | no |  |
| 8 | `/sage/` | page | Service detail template (page, not CPT) | XML (Elementor) + live check | 417 | no |  |
| 9 | `/web-scraping/` | page | Service detail template (page, not CPT) | XML (Elementor) + live check | 495 | no |  |
| 10 | `/oracle-fusion-erp-solution/` | page | Service detail template (page, not CPT) | XML (Elementor) + live check | 495 | no |  |
| 11 | `/privacy-policy/` | page | Legal template (as privacy-policy) | XML (post_content) | 634 | no |  |
| 12 | `/operating-backbone-4000-unit-portfolio-2/` | page | Case-study detail template | XML (Elementor) + live check | 553 | no | near-duplicate pair (86% similar); keep both live; no h1 on live page; add one |
| 13 | `/operating-backbone-4000-unit-portfolio-3/` | page | Case-study detail template | XML (Elementor) + live check | 653 | no | near-duplicate pair (86% similar); keep both live |
| 14 | `/mysterious-ai-behavior/` | post | Insights article template (served at root path) | XML (post_content) | 613 | no | live text includes byline/recent-posts chrome; use XML |
| 15 | `/best-databse-debate/` | post | Insights article template (served at root path) | XML (post_content) | 990 | no | live text includes byline/recent-posts chrome; use XML |
| 16 | `/erp-implementation-tips/` | post | Insights article template (served at root path) | XML (post_content) | 604 | no | live text includes byline/recent-posts chrome; use XML |
| 17 | `/current-outlook/` | post | Insights article template (served at root path) | XML (post_content) | 450 | no | live text includes byline/recent-posts chrome; use XML |
| 18 | `/subprime-crisis-simple-explanation/` | post | Insights article template (served at root path) | XML (post_content) | 552 | no | live text includes byline/recent-posts chrome; use XML |
| 19 | `/programming-language-developer-bias/` | post | Insights article template (served at root path) | XML (post_content) | 651 | no | live text includes byline/recent-posts chrome; use XML |
| 20 | `/decoding-decyphr-client-success/` | post | Insights article template (served at root path) | XML (post_content) | 656 | no | live text includes byline/recent-posts chrome; use XML |
| 21 | `/challenges-data-science-analytics/` | post | Insights article template (served at root path) | XML (post_content) | 628 | no | live text includes byline/recent-posts chrome; use XML |
| 22 | `/language-models-chatgpt-4-chatgpt-5/` | post | Insights article template (served at root path) | XML (post_content) | 673 | no | live text includes byline/recent-posts chrome; use XML |
| 23 | `/leisure-coding-side-projects/` | post | Insights article template (served at root path) | XML (post_content) | 666 | no | live text includes byline/recent-posts chrome; use XML |
| 24 | `/ai-language-models/` | post | Insights article template (served at root path) | XML (post_content) | 696 | no | live text includes byline/recent-posts chrome; use XML |
| 25 | `/housing-market-proptech-revolution/` | post | Insights article template (served at root path) | XML (post_content) | 595 | no | live text includes byline/recent-posts chrome; use XML |
| 26 | `/housing-market-trends/` | post | Insights article template (served at root path) | XML (post_content) | 639 | yes | live text includes byline/recent-posts chrome; use XML |
| 27 | `/2024-bitcoin-halving/` | post | Insights article template (served at root path) | XML (post_content) | 1550 | yes | live text includes byline/recent-posts chrome; use XML |
| 28 | `/website-domain-management-guide/` | post | Insights article template (served at root path) | XML (post_content) | 1000 | yes | live text includes byline/recent-posts chrome; use XML |
| 29 | `/domain-email-migration-mistakes/` | post | Insights article template (served at root path) | XML (post_content) | 808 | yes | live text includes byline/recent-posts chrome; use XML |
| 30 | `/medical-science-data-decyphr/` | post | Insights article template (served at root path) | XML (post_content) | 770 | yes | live text includes byline/recent-posts chrome; use XML |
| 31 | `/tenant-ledger-errorsthe-silent-risk-undermining-portfolio-reporting-in-yardi-mri/` | post | Insights article template (served at root path) | XML (Elementor) + live check | 972 | yes | live text includes byline/recent-posts chrome; use XML |
| 32 | `/portfolio-level-visibility-isnt-a-dashboard-problem-its-a-data-integrity-problem-2/` | post | Insights article template (served at root path) | XML (Elementor) + live check | 939 | yes | live text includes byline/recent-posts chrome; use XML |
| 33 | `/month-end-close-fails-yardi-mri/` | post | Insights article template (served at root path) | XML (Elementor) + live check | 905 | yes | live text includes byline/recent-posts chrome; use XML |
| 34 | `/service/enterprise-data-warehouse/` | service | Service detail template | XML (Elementor) + live check | 440 | no |  |
| 35 | `/service/application-management/` | service | Service detail template | XML (Elementor) + live check | 308 | no |  |
| 36 | `/service/erp-implementation/` | service | Service detail template | XML (Elementor) + live check | 100 | no | live scrape misses hidden tab/accordion text; XML is complete |
| 37 | `/service/cloud-infra-deployment/` | service | Service detail template | XML (Elementor) + live check | 466 | no |  |
| 38 | `/service/data-aggregation-mining/` | service | Service detail template | XML (Elementor) + live check | 499 | no |  |
| 39 | `/service/accounting-support/` | service | Service detail template | XML (Elementor) + live check | 494 | no |  |
| 40 | `/service/financial-planning-analysis/` | service | Service detail template | XML (Elementor) + live check | 486 | no |  |
| 41 | `/service/netsuite/` | service | Service detail template | XML (Elementor) + live check | 411 | no |  |
| 42 | `/service/yardi-voyager/` | service | Service detail template | XML (Elementor) + live check | 418 | no |  |
| 43 | `/service/database-development/` | service | Service detail template | XML (Elementor) + live check | 333 | no |  |
| 44 | `/service/application-development/` | service | Service detail template | XML (Elementor) + live check | 396 | no |  |
| 45 | `/service/microsoft-dynamics/` | service | Service detail template | XML (Elementor) + live check | 451 | no |  |
| 46 | `/service/data-analytics/` | service | Service detail template | XML (Elementor) + live check | 447 | no |  |
| 47 | `/service/it-infra-management/` | service | Service detail template | XML (Elementor) + live check | 319 | no |  |
| 48 | `/service/python-modules/` | service | Service detail template | XML (Elementor) + live check | 113 | no | live scrape misses hidden tab/accordion text; XML is complete |
| 49 | `/service/business-planner/` | service | Service detail template | XML (Elementor) + live check | 17 | no | THIN (~15 words): a one-line approach blurb, not a real service |
| 50 | `/service/business-strategy/` | service | Service detail template | XML (Elementor) + live check | 16 | no | THIN (~15 words): a one-line approach blurb, not a real service |
| 51 | `/service/business-intelligence/` | service | Service detail template | XML (Elementor) + live check | 19 | no | THIN (~15 words): a one-line approach blurb, not a real service |
| 52 | `/footer/` | archive | DECISION: junk WP footer-builder archive | live scrape only | 73 | no |  |
| 53 | `/footer/footer-business-1/` | archive | DECISION: junk WP footer-builder item | live scrape only | 56 | no |  |
| 54 | `/category/consulting/` | archive | Insights category template | live scrape only | 260 | no |  |
| 55 | `/service-category/business/` | archive | Archive template (services in category) | live scrape only | 41 | no |  |
| 56 | `/service-category/solutions/` | archive | Archive template (services in category) | live scrape only | 99 | no |  |

## Decisions needed
1. **Thin pages** (`/service/business-strategy/`, `/service/business-planner/`, `/service/business-intelligence/`): keep live at their URL with a theme template filled out from their real topic, or 301 to `/services/`? Default if no answer: keep live, fill, flag in NEEDS-REVIEW.md.
2. **Near-duplicates** `/operating-backbone-4000-unit-portfolio-2/` and `-3/`: both stay live. Which one is canonical? Default: `-3` (has the h1 and the fuller title); `-2` gets `rel=canonical` pointing to `-3`.
3. **WP junk pages** `/footer/` and `/footer/footer-business-1/` (footer builder items, indexable by mistake): default is 301 to `/` (they hold a contact footer, not content). Say if you want them kept.

## Facts
- All 56 URLs return 200 and are index,follow with self canonical today.
- 17 of 20 posts are plain HTML in the XML; 3 posts, 11 pages and all 18 services come from Elementor.
- Only 12 pages have a hand-written meta description on the live site; the rest need one written (title pattern today: `<Title> - Decyphr`).
- Categories: all 20 posts are in `Consulting`. Service categories: `business` = business-strategy, business-planner; `solutions` = netsuite, yardi-voyager; the other 14 services have none.
- Live site says Bangalore (Jayanagar), Pvt Ltd; confirm the contact details to use before launch.