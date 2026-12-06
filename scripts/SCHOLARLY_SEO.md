# Scholarly SEO — zero-cost publication tooling

This offline standard-library Python generator is shared by the two public
research libraries. It performs no network requests and uses no API keys,
paid services, package installation, or external AI. It preserves all PDFs,
LaTeX sources, featured positions, and existing native article pages.

## Publish with SEO

After staging or adding publications and before the normal publication commit,
run the command for this repository:

    python scripts/scholarly_seo.py --library pub --write

Review the resulting diff and include the generated files in the ordinary
publication commit. The existing GitHub Pages deployment remains unchanged.
For a read-only inventory, omit --write. For a fixture test, use --self-test.
The read-only GitHub Actions audit runs on changes to the website or this tool.
It does not push commits or change Pages settings.

The tool reads the MCSI JSON catalog or PUB's homepage and archive publication
cards. It preserves existing article landing pages, checks their citation
metadata and local PDF targets, and generates stable overview pages only when
a publication has no suitable existing landing page. It retains existing sitemap
entries (including unresolved legacy entries, reported for review), adds valid
catalog targets and creates a crawlable generated publication index. The
generator intentionally does not crawl unpublished source directories.

## Metadata policy

For a PDF with a same-basename .tex source, simple literal title, author, date
and abstract fields may be reused when unambiguous. Only Brian Tenneson is
automatically recognized from the literal author field. Complex LaTeX,
other author credits, and missing dates require review; those entries get an
ordinary overview without scholarly citation tags. A catalog blurb is not
an abstract. No guessed dates, author names, DOI, journal, peer-review claim
or AI-generated abstract are inserted.

To supply reviewed bibliographic data, add an entry keyed by the PDF's path
relative to docs/ in scripts/scholarly_metadata.json, e.g. (fictional example):

    {
      "papers/example.pdf": {
        "reviewed": true,
        "title": "Exact manuscript title",
        "authors": ["Brian Tenneson"],
        "date": "2026-12-05",
        "abstract": "Complete original abstract, transcribed from the manuscript."
      }
    }

The generated pages use exact reviewed metadata, canonical URLs, direct PDF
links, Open Graph text, and structured scholarly data where appropriate.
Missing metadata on existing hand-authored pages is reported, not overwritten.
No indexing or ranking is guaranteed. The audit is a repository-level check,
not a browser crawl or independent mathematical review.

## Strict cost and change boundaries

Use only public-repository standard GitHub-hosted runners (currently free)
or the offline Python command. Do not enable paid runners, paid storage,
paid SEO, paid APIs or subscriptions. If the repository becomes private or
free runner terms change, disable the workflow and use the offline command.
There is no automated commit, PR, deployment migration, or billing change.
