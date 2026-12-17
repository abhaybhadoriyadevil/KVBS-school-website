# Deployment Checklist – Kids Valley Bagless School

1. Run `npm run seo:check` and confirm all checks pass (`exit code 0`).
2. Review `MISSING-BRANCH-INFORMATION.md` with the school office; update Banmore details if available and rerun `python scripts/build_seo_pages.py`.
3. Deploy `dist/` to `main` and `gh-pages` (preserving `CNAME` and `googlee78aaf9f9e271c6a.html` on `gh-pages`).
4. Verify live HTTP responses on production (`https://kidsvalleybagless.in/`):
   - Confirm `200` on `/`, `/about/vision`, `/admissions`, `/contact`, `/locations/`, `/locations/gwalior/`, `/play-school-in-gwalior/`, `/sitemap.xml`, and `/robots.txt`.
   - Confirm `404` on `/nonexistent-test-url-12345`.
5. Submit `https://kidsvalleybagless.in/sitemap.xml` in Google Search Console and Bing Webmaster Tools.
6. Run PageSpeed Insights on mobile and desktop for `/`, `/locations/gwalior/`, and `/admissions`.
