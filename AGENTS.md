# Publishing to PUB

For an authorized request such as “publish to PUB slot 1”, use the connected GitHub app directly on btenneson/pub. No Windows checkout, local Git installation, token from the user, or batch file is needed. Keep the request scoped to PUB unless another destination is requested.

1. Resolve the requested editions and sources. Read main's current commit and fetch the needed paths at that revision. The public home is docs/index.html. A collection's index.html belongs inside its own directory.
2. Check for existing paths and duplicate PDF digests. Preserve prior editions, URLs, and unrelated cards. For slot 1, use a fresh short directory under docs/slot1/ and prepend the new cards inside #grid. Include direct PDF downloads and links to /pub/pdf-reader.html?file= with the URL-encoded absolute /pub/ PDF path.
3. Follow docs/PERMALINK_POLICY.md for subject pages. Keep scripts/publications.json and docs/search-index.json in sync for the new entries. Validate file hashes, page counts, quotes and link targets. Preserve existing custom homepage content.
4. Use GitHub create_blob with base64 for binary files. Check the returned Git blob SHA against the original. Use create_tree based on the current commit with only the intended changed paths. Never start from an empty tree for a publication.
5. Create one commit with that parent, inspect the changed paths and advance main with update_ref, force false. If main moved, re-read and reapply. Never force-push. Verify the committed files, Pages deployment and public links. Report any pending checks separately.
