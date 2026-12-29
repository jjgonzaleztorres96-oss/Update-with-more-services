# SEO playbook: Cornerstone Pro Painting

Working reference for anyone (human or Claude) doing SEO on this site. Every rule below was confirmed against a cited source in December 2026. Recheck anything marked as time-sensitive before relying on it, and add new findings with a source and date.

Last updated: 2026-12-28

---

## 1. How Google ranks a local painter

Two separate result types matter, and they reward different things.

### The map pack (Google Business Profile)

Google says local results depend on **relevance, distance and prominence**, and that you cannot pay for a better local ranking. [Google: tips to improve local ranking](https://support.google.com/business/answer/7091?hl=en)

Practitioner survey, top factors for the map pack in 2026, in order ([Whitespark 2026 Local Search Ranking Factors](https://whitespark.ca/local-search-ranking-factors/)):
1. Primary Google Business Profile category
2. Distance from the searcher to the business
3. Keywords in the business name (see the warning below)
4. Then open hours, star rating and review count, all in the top ten

This is a survey of SEO practitioners, not something Google has disclosed.

What tests have shown ([Sterling Sky](https://www.sterlingsky.ca/does-the-service-area-in-google-my-business-impact-ranking/), single-agency tests, mostly 2022 to 2025):
- **The service-area list does not affect ranking.** It only changes what's shown on the map. Ranking follows the verified address.
- **Hiding the address hurt rankings** in a home-services test, and they recovered when it was shown again. ([source](https://www.sterlingsky.ca/hiding-address-google-business-ranking/))
- **Google's preset services help ranking** measurably; custom services help much less. ([source](https://www.sterlingsky.ca/services-in-google-business-profile-impact-ranking/))
- **Reviews with written text help more** than star-only reviews.
- **Keywords in the business name help, but they break Google's rules** and can get the profile suspended. ([Google guidelines](https://support.google.com/business/answer/3038177), [Sterling Sky](https://www.sterlingsky.ca/keyword-stuffing-gmb-name/)) Use the real legal or trading name only.

**For Cornerstone:** the profile is anchored at 3838 Bathurst St, North York. Keep the address visible. Choose the most accurate primary category (Painter / Painting contractor). Add every relevant preset service. Do not add city names or keywords to the business name.

### Reviews, the biggest lever you control

From BrightLocal's 2026 Local Consumer Review Survey (1,002 US adults; [source](https://www.brightlocal.com/research/local-consumer-review-survey/)):
- 97% of consumers read reviews for local businesses. 41% always read them before choosing.
- 47% would not use a business with **fewer than 20 reviews**.
- 74% focus on reviews from **the last three months**, so a steady flow beats a one-off burst.
- 31% will only use a business rated **4.5 stars or higher** (up from 17% in 2025).
- 89% expect the owner to **reply to reviews**. 42% would avoid a business that never replies.
- 45% now ask AI tools for local business recommendations (up from 6% in 2025).

**Rules:** never buy, swap or incentivize reviews; it breaks Google's policy and risks the profile. Ask every customer (not only happy ones: selective asking is "review gating" and breaks Google policy), at the end of every job, with a direct review link. Reply to every review.

### Normal search results (the website)

Covered by sections 2 to 4 below.

---

## 2. Content rules (the main risk for this site)

### Scaled content abuse

Google's spam policy explicitly lists **using generative AI to create many pages with little value for users** as scaled content abuse. The test is intent and value, not whether AI was used. ([Google spam policies](https://developers.google.com/search/docs/essentials/spam-policies), [March 2024 policy post](https://developers.google.com/search/blog/2024/03/core-update-spam-policies))

- AI use is allowed. "Appropriate use of AI or automation is not against our guidelines." ([Google, 2023](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content))
- Google says to **manually fact-check and review all AI-generated content** before publishing. ([source](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content))
- **Creating separate content for every query variation**, mainly to rank or to be picked up by AI answers, violates the scaled content policy. ([Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)) In May 2026 Google clarified that spam policies also apply to AI answers in Search. ([documentation updates](https://developers.google.com/search/updates))

**Where this site is exposed:**
- Originally 13 blog posts with "North York" in the URL, several targeting almost the same search. **Partly fixed on 2026-12-29:** 4 posts were merged into 3 and 301-redirected in `vercel.json`, which leaves 9 North York posts.
- About 46,000 AI-written words were added to the 12 service pages in December 2026, all with a heavy North York angle. **Partly fixed on 2026-12-29:** "North York" mentions in the service page bodies were cut from 31–50 per page to 10–22.
- `painters-etobicoke` shares about 79% of its distinctive wording with `painters-north-york`. **Still open:** it needs real Etobicoke jobs and details from the owner.

**Before adding more content:** watch Search Console for 4 to 6 weeks after the December 2026 additions. Then merge overlapping North York posts into one strong page, and redirect the rest to it. Every new page should answer a question no other page on the site answers.

### Helpful content

Google's self-check asks **who** made the content, **how** it was made and **why**. Content should exist mainly to help people, not to attract search traffic. ([Google: helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content))

E-E-A-T stands for experience, expertise, authoritativeness and trust. It describes what quality raters look for, but it is not itself a direct ranking factor. Experience was added in December 2022. ([source](https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t))

**What builds this for a painter:** real job photos and videos with locations; named team members; specific project write-ups (what was done, which products, how long it took); real prices or ranges; genuine reviews. Generic "tips" copy does not.

---

## 3. Technical rules

| Topic | Rule | Source |
|---|---|---|
| Sitemap `priority` and `changefreq` | Google ignores both | [Google: build a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) |
| Sitemap `lastmod` | Used only if consistently accurate; update only for significant changes | same |
| FAQ rich results | Discontinued: stopped showing in Search from 7 May 2026, and the documentation was removed in June 2026. FAQ sections still help readers; `FAQPage` markup no longer earns a rich result. | [Google documentation updates](https://developers.google.com/search/updates) |
| Core Web Vitals (75th percentile of real visits) | **LCP** ≤ 2.5 s good, > 4 s poor. **INP** ≤ 200 ms good, > 500 ms poor (INP replaced FID in March 2024). **CLS** ≤ 0.1 good, > 0.25 poor. | [web.dev: Web Vitals](https://web.dev/articles/vitals) |
| Canonical tags | One self-referencing canonical per page, using the `https://www` clean URL | site convention, audited 2026-12-28 |

**Site setup (static HTML on Vercel):**
- `vercel.json` has `cleanUrls: true` and `trailingSlash: false`. Old `/page.html` URLs permanently redirect to `/page`; that's why Search Console lists about 49 "pages with redirect". It's correct and intentional.
- The bare domain redirects to `www`.
- Internal links must use the clean form: `href="services"`, never `services.html`.
- `privacy-policy` and `404` are noindexed on purpose and must stay out of the sitemap.
- The homepage carries `LocalBusiness` structured data (`@id` `#business`). Service pages reference it.
- `FAQPage` markup exists on 9 pages. It is harmless but no longer produces rich results.

**Checklist for every new page:** clean URL; one self-referencing canonical; a unique title and meta description; in `sitemap.xml` with an accurate `lastmod`; linked from at least 2 or 3 relevant pages (not only the blog index); no wording copied from another page; readable on a 360 px phone.

---

## 4. Algorithm update timeline (time-sensitive)

From Google's [Search Status Dashboard](https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history), [Search Engine Land](https://searchengineland.com/google-algorithm-updates-2026-in-review-5-core-updates-and-5-spam-updates-504742) and [Search Engine Roundtable](https://www.seroundtable.com/google-2026-algorithm-updates-infographic-42801.html):

- **2025 core updates:** March 13, June 30, December 11. **Spam update:** August 26.
- **2026 core updates:** March 27 to April 8; May 21 to June 2; November 10 to 24; December 2 to 18.
- **2026 spam updates:** March 24–25; June 24–26; August 18–21; September 24 to October 8; December 8–9.
- **Expected:** a January 2027 core update.

**Implication:** traffic swings during and just after an update are normal. Compare Search Console periods that sit outside update windows, and wait until a rollout has finished before reacting.

---

## 5. Priority actions for Cornerstone (in order)

1. **Google Business Profile:** check the primary category, add all preset services, keep the address visible, and keep the business name free of keywords.
2. **Reviews:** set up a routine of asking at every job completion, aiming for a steady flow every month. Reply to all of them. Goal: well past 20 reviews, mostly from the last three months.
3. **Search Console:** after the January 2027 core update, review the December content changes. If service pages or the North York posts lose impressions, treat the scaled-content risk as confirmed.
4. **Consolidate** the overlapping North York blog posts and rewrite `painters-etobicoke` with Etobicoke-specific content.
5. **Internal links:** link the service pages to `painters-north-york`. It had only 2 internal links pointing to it as of 2026-12-28.
6. **Real experience content:** project write-ups with photos, products used, timelines and neighbourhood. This is what AI-written filler cannot fake.

---

## 6. Change log

- **2026-12-29, Step 1 (technical, no visible change):** new title and meta description patterns. Homepage: "Painting Company in Toronto & the GTA". Services: "[Service] in Toronto & North York". City pages: "House Painters in [City], ON". Plus About, Services, Gallery, Areas and Blog. Every public page now has Open Graph and Twitter tags. Share images: `og-default.jpg` (1200×630, from the homepage hero) and `og-[service].jpg` per service page. Homepage `LocalBusiness` data: real Facebook URL, TikTok added, project photos as `image`. Service schema `areaServed` is now Toronto + North York. Verified pixel-identical on desktop and mobile for all pages (the homepage carousel region varies between captures regardless).
- **2026-12-29, Step 2 (speed, no visible change):** homepage before/after videos now use `preload="none"` with a poster image (`ba-poster-*.webp`) and play only while the section is on screen (IntersectionObserver in index.html). Five large carousel clips re-encoded from 1280×2276 at about 4 Mbps to 720 px wide (CRF 25), which cut them from 17 MB to 3.8 MB. Team photos on About are now WebP: 2.5 MB became 100 KB. Old design screenshots are excluded from the deploy via `.vercelignore`. Measured locally, homepage bytes at load went from 11.4 MB to 2.6 MB on desktop and from 6.2 MB to 1.5 MB on mobile.
- **2026-12-29, Step 3 (visible, approved by owner):** the Google Business Profile name is confirmed as "Cornerstone Pro Painting" and is now used everywhere: footer brand, copyright, body copy. Footer city list links to the city pages. Homepage H1 is now the keyword line "House Painters in Toronto & North York | Since 2009"; the slogan became `p.hero-title` and keeps its look. A new homepage "Service Areas" grid (`.home-areas`) links all 10 city pages. Service H1s add "in Toronto & North York", and the first North York mention in each service body links to /painters-north-york. Areas and Blog titles are now H1s. Open issue: service pages mention "North York" 33–52 times each, which is a stuffing risk to address in Step 6.
- **2026-12-29, Step 6 part 1 (content consolidation, owner asked to start before the January data):**
  - **Merged** `blog-professional-painters-north-york` into `blog-how-long-does-painting-take-north-york` (timelines). Merged `blog-north-york-house-and-commercial-painters` into `blog-north-york-commercial-painters`. Merged `blog-trying-to-find-painters-north-york` and `blog-north-york-house-painters` into `blog-trusted-painters-north-york`, now retitled "Hiring a Painter in North York: What to Look For and How It Works".
  - **Redirects:** 301s for both `/slug` and `/slug.html` are in `vercel.json`. The 4 files were deleted (recoverable from git), removed from the sitemap, and every internal link and related card was repointed.
  - **Service pages:** "North York" was removed from generic H2s (Issues, Products, FAQ, Prep). Section labels now name the topic. Repetitive phrases were trimmed. Kept: the intro section, the neighbourhoods list, the cost section, the shop address and neighbourhood names.
  - **Blog links:** in-text links in posts are now accent orange.
  - **Measure:** impressions and clicks for the 3 merged URLs, plus the service pages, from late January 2027.
- **Baseline for measuring:** compare Search Console impressions and click-through rate per page from 2027-01-05 onward against the 4 weeks before 2026-12-29. Expect noise from the January 2027 core update.

## 7. Known gaps in this playbook

- Built from search-engine excerpts of the sources above. The live pages could not be opened from the work environment (its network policy blocks them), so exact wording should be confirmed on the pages themselves.
- Has no Search Console, Google Business Profile, rank tracking or backlink data yet. Add findings from those when available.
