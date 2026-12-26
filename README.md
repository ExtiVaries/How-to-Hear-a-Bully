# How to Hear a Bully

**Recognizing the Language of Power and Manipulation** is a free, plain-language civic guide. It teaches readers to spot misleading accusations and labels in politics, to separate evidence from impression, and to apply the same standards to leaders they admire as to leaders they oppose.

## Read it

- [Rhetoric in Practice — verified examples tracker](rhetoric-examples.md) ([web page](https://extivaries.github.io/How-to-Hear-a-Bully/rhetoric-examples.html))
- [Presidential Records Release & Extension Tracker](pra-release-tracker.md) ([web page](https://extivaries.github.io/How-to-Hear-a-Bully/pra-release-tracker.html); [case register](docs/pra-extension-tracker/events.csv)) — selected verified PRA extension cases; publication status tracked separately.
- [The guide](how-to-hear-a-bully.md) (second edition, October 2026)
- [Notes and verification](how-to-hear-a-bully-notes.md), with source notes, case-by-case verification records and the revision ledger
- [Read the guide online](https://extivaries.github.io/How-to-Hear-a-Bully/) or [open its sources and verification records](https://extivaries.github.io/How-to-Hear-a-Bully/notes.html).

## Practical Guides collection

The collection includes a small hub, a methods page, and the reviewed Crisis and Trust guides. The Bully reading address stays the same. The original crisis homepage copy is retained as an editorial draft; the current web copy is in `docs/practical-guides/homepage.md`.

- [Collection homepage source](docs/practical-guides/homepage.md)
- [How we check our work](docs/practical-guides/methods.md)
- [Why Does Everything Feel Like a Crisis?](docs/crisis-guide/why-does-everything-feel-like-a-crisis.md) and [source notes](docs/crisis-guide/why-does-everything-feel-like-a-crisis-notes.md)
- [Crisis editorial review record](docs/crisis-guide/FINAL-CHECK.md)
- [Who to Trust When It All Breaks Down?](docs/trust-guide/who-to-trust-when-it-all-breaks-down.md) and [seven source notes](docs/trust-guide/who-to-trust-when-it-all-breaks-down-notes.md)
- [Trust editorial review record](docs/trust-guide/FINAL-CHECK.md)
- [Original collection website checks](docs/practical-guides/PUBLICATION-CHECK.md) and [Trust website checks](docs/trust-guide/PUBLICATION-CHECK.md)

The collection's web routes are `practical-guides/`, `practical-guides/methods.html`, `crisis/`, `crisis/notes.html`, `trust/`, and `trust/notes.html`. GitHub Pages publishes the site from `claude/project-thread-i83pmv`. [Open the collection](https://extivaries.github.io/How-to-Hear-a-Bully/practical-guides/), [read the Crisis guide](https://extivaries.github.io/How-to-Hear-a-Bully/crisis/), or [read the Trust guide](https://extivaries.github.io/How-to-Hear-a-Bully/trust/).

### Planned community claim tracker

The collection is planning an interactive resource for people who ask, "Is this true?" The first release would be a bounded manual pilot with reviewed evidence, assessments of claims as they circulate, visible corrections, and followed updates. Authorized automatic discovery is a later gated stage.

- [First-version product specification](docs/claim-tracker/v1.md)
- [Next Claude verification handoff](docs/claim-tracker/claude.md)
- [Initial review summary](docs/claim-tracker/review.md), [full original report](docs/claim-tracker/review-detailed.md), and [historical follow-up](docs/claim-tracker/FOLLOWUP.md)
- [Response to initial and follow-up findings](docs/claim-tracker/REVISIONS.md)

The follow-up judged the earlier revision ready after specified revisions and found the five initial blockers resolved in writing. The latest spec addresses its remaining report-triage, removal-accountability, private-record expiry, lead-evidence, and revision-type requirements. Verification of these latest edits and implementation checks remain pending. There is no functioning tracker or live import yet. Hosting, sources, initial niche, participation notice, and contribution/reuse terms remain launch decisions. The existing collection continues to serve static reading pages.

### Build and preview

The site is static HTML, served without a build step by GitHub Pages. To update the collection, Crisis or Trust pages, edit the Markdown in `docs/practical-guides/`, `docs/crisis-guide/` or `docs/trust-guide/`, then run:

```sh
# Python 3.9+ and Pandoc 3 are required to regenerate the six collection, Crisis and Trust pages.
python3 scripts/build_suite.py
python3 scripts/check_site.py
python3 -m http.server 8765
```

Open `http://localhost:8765/practical-guides/`. Commit the generated HTML alongside source changes. The builder deliberately does not regenerate the existing Bully pages; keep their HTML and Markdown synchronized when editing their prose. The shared navigation styling lives in `assets/practical-guides.css`.

The collection, Crisis and Trust pages have no client-side JavaScript, analytics, external fonts, or form backend. The JSON-LD script blocks contain metadata only. A link to GitHub issues is the correction route; it requires a GitHub account and posts publicly. Research dates are editorial dates, not link-check or build dates.

### Search and AI retrieval

Each page supplies a canonical URL, structured metadata, a sitemap link and a Markdown alternative. The collection's [text index](llms.txt) points readers and tools to the guides, their sources and their limits. These features support retrieval and citation; they do not guarantee search rankings or inclusion in AI answers.

[Discovery maintenance](DISCOVERY.md) covers the existing Google/Bing setup and IndexNow notifications after publication. `python3 scripts/submit_indexnow.py` previews the URLs without sending; add `--submit` after deployment to notify participating engines of actual changes. No research date or reuse license is changed by this setup.

## Cite it

Exti. *How to Hear a Bully: Recognizing the Language of Power and Manipulation*. Second edition, October 2026. https://extivaries.github.io/How-to-Hear-a-Bully/

The guide aims to apply the same standards across political affiliations. Its notes distinguish original statements, contrary evidence, interpretations, and unresolved questions. Readers can follow those sources and the revision history when evaluating its conclusions.

## What's here

| File | Purpose |
|---|---|
| `how-to-hear-a-bully.md` | Main guide (Markdown source) |
| `how-to-hear-a-bully-notes.md` | Sources, verification appendix, revision ledger |
| `index.html`, `notes.html` | Web pages built from the Markdown files |
| `.nojekyll` | Tells GitHub Pages to serve the HTML as is |
| `sitemap.xml` | Lists the guide, notes, and collection pages for search engines |
| `llms.txt` | Optional text index of the guide and supporting material; not required for search or AI citations |
| `LICENSE` | Full text of CC BY 4.0 (see License below for the author's extra permission) |
| `DISCOVERY.md` | Site-owner instructions for search indexing and maintaining discovery metadata |

## Corrections

The guides are meant to practice the discipline they teach. If you find a misquotation, a broken link or missing context, please [open an issue](https://github.com/ExtiVaries/How-to-Hear-a-Bully/issues) with the original source.

## License

Copyright 2026 Exti. *How to Hear a Bully* and its notes are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The full text is in [LICENSE](LICENSE).

**Extra permission from the author:** if your use is not commercial, you don't need to credit me. Share it, copy it, translate it, adapt it, or teach from it freely. Commercial use, meaning anything you sell or use to make money, is also allowed, but it must credit the work as "How to Hear a Bully, by Exti" with a link to https://extivaries.github.io/How-to-Hear-a-Bully/ and say whether you changed it.

Quotations and translations of other people's words (Thucydides, Confucius, Orwell, politicians, journalists and others) belong to their own authors or translators and are not covered by this license. They are quoted here for commentary and education.

The same CC BY 4.0 license and extra noncommercial credit permission apply to the original Crisis and Trust guides and their notes, and to the original collection and methods prose. Share them, copy them, translate them, adapt them, or teach from them freely. Commercial use, meaning anything you sell or use to make money, must credit the matching work below, link to its canonical address, and say whether you changed it. Other CC BY 4.0 terms still apply; the extra permission waives author credit for noncommercial use.

| Original written resource | Commercial credit | Canonical address |
| --- | --- | --- |
| Why Does Everything Feel Like a Crisis? and its notes | "Why Does Everything Feel Like a Crisis?, by Exti" | https://extivaries.github.io/How-to-Hear-a-Bully/crisis/ |
| Who to Trust When It All Breaks Down? and its notes | "Who to Trust When It All Breaks Down?, by Exti" | https://extivaries.github.io/How-to-Hear-a-Bully/trust/ |
| Practical Guides | "Practical Guides, by Exti" | https://extivaries.github.io/How-to-Hear-a-Bully/practical-guides/ |
| How we check our work | "How we check our work, by Exti" | https://extivaries.github.io/How-to-Hear-a-Bully/practical-guides/methods.html |

This permission covers the original prose on the Practical Guides collection and methods pages, and the original Bully, Crisis and Trust guides and their notes. It does not cover application implementation code, upstream datasets, linked sources, or third-party materials, including quotations and translations of other people's words. Don't Pay a Middleman and Plant Climate Map remain separate applications with their own scope, sources and reuse terms.

## Complain or Constrain? — published web edition

The owner authorized the complete [Complain or Constrain? guide](https://extivaries.github.io/How-to-Hear-a-Bully/complain/) and [source notes](https://extivaries.github.io/How-to-Hear-a-Bully/complain/notes.html) on 2 November 2026. The substantive manuscript is unchanged. Build with `python3 scripts/build_suite.py`; check with `python3 scripts/check_site.py`. Publication does not certify independent legal review, which has not been obtained. No additional reuse grant is assigned to this guide, its notes or the K.M.K. companion. Other resources retain their existing terms. See [the release record](docs/complain-guide/PUBLICATION-2026-11-02.md).

[What Does Protection Justify?](https://extivaries.github.io/How-to-Hear-a-Bully/complain/protection.html) and its [source notes](https://extivaries.github.io/How-to-Hear-a-Bully/complain/protection-notes.html) are a companion to the complete guide. Owner editorial acceptance and publication authorization: 27 November 2026. The v0.2 challenge was an AI editorial review; no separate multi-reader session or independent qualified legal review is represented. The separate rhetoric entry and unrelated publication decisions are outside this release.
