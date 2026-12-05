# Pre-publish checks for nihongo-iryo.com

These are the checks that should pass before a production change to [nihongo-iryo.com](https://nihongo-iryo.com) goes live. They follow the test types required for this site (and the operator’s other health sites): smoke, regression, visual, cross-browser / real-device, localization, and contrast / accessibility.

Do not deploy a build that fails any applicable check. Record which checks ran, and the result, in the production log.

The live site is a static, bilingual (Japanese and English) directory hosted on Vercel. There is no booking form; the main actions on a listing are call, directions, and the official website.

## 1. Smoke

On the exact build that would be deployed:

- Home pages `/` and `/en/` load.
- A country page loads (for example `/nl.html` and `/en/nl.html`).
- A city page and a type-list page load (for example Amsterdam, and a dental or doctor list).
- At least one listing page loads, including the operator’s clinic: `/listings/nl-alter-physio-amsterdam.html`.
- Primary actions work: official-site link, phone link (`tel:`), and directions link.
- The search / country picker on the home page works (it needs JavaScript).

## 2. Regression

Pages and rules you did not intend to change still hold:

- Each HTML page has exactly one `<h1>` (except utility pages such as 404).
- JSON-LD on listing and index pages parses as JSON.
- Internal links and in-page anchors resolve in the built tree.
- In default (non-distance) card lists, the operator’s own clinics stay last: `nl-alter-physio-amsterdam` and `nl-alter-physio-amstelveen`.
- Distance sort (“near me”) must **not** pin the operator last; it sorts by distance only.
- The operator disclosure pages (`/operator.html`, `/en/operator.html`) exist, and every ordinary page links to them in the footer.
- The built output must not contain Google Analytics, a tag manager snippet, or a cookie-consent banner. Search Console is used without GA (decision of 21 November 2026).
- Listing notes still avoid wording the site does not use, including “監修” (editorial supervision) and treatment-effect claims.

## 3. Visual regression

Screenshot the key path before and after, then compare for unintended layout shifts and horizontal overflow:

- Japanese: home, a country page, a city page, a type list.
- English: the same steps under `/en/`.

Typical examples: `/`, `/nl.html`, `/nl/amsterdam/`, `/nl/amsterdam/dental/`, and the English equivalents.

## 4. Cross-browser and real-device

Check iPhone Safari, Android Chrome, and a desktop window at a mobile width. Pay attention to:

- the header and country / search controls
- listing action buttons (call, directions, official site)
- the install / home-screen banner, if it appears
- any overflow or unusable tap targets

## 5. Localization

The directory ships in Japanese and English. For both locales, check:

- no overflowing or cut-off text
- no missing translations on the pages you touched
- no broken layout caused by longer English or Japanese strings
- language switchers land on the matching page

## 6. Contrast and accessibility

- Body text contrast is at least 4.5:1 (WCAG AA).
- Images have meaningful `alt` text (or are decorative and marked as such).
- Controls are usable with a keyboard and a screen reader.
- Visible focus is present on links and buttons.
- `tel:` and official-site links have accessible names.

## After deploy

- Confirm the change on the live URL.
- Confirm a key page you did not edit still looks right.
- Write down the new deploy id and the rollback deploy id.

## What this checklist is not

- It is not a medical review of a clinic.
- Rechecking a listing’s official source (`source_url`, `last_checked`) is a separate, ongoing data task, not a substitute for the six checks above.
