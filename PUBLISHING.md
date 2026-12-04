# Publishing checklist

This covers what's still needed before submitting `madison-park-holiday-feast` to the Claude plugin directory, the OpenAI (ChatGPT/Codex) plugin directory and the Gemini CLI extension gallery. Requirements were checked on 2026-11-02, and the OpenAI category, version and Gemini rules again on 2026-12-04, against the docs linked at the bottom. Re-check them before submitting.

The plugin folder is `plugins/madison-park-holiday-feast/`. The Claude and OpenAI directories read the plugin's manifest, README and LICENSE from there. Gemini CLI reads them from a release archive built from it.

## Already done

- [x] **License.** Proprietary, free to use: [`LICENSE`](LICENSE), with a copy in the plugin folder. `license` is set in both manifests, and every single-skill zip includes the license. `build_dist.py` fails if the two copies differ.
- [x] **Distinctive name.** Renamed from the generic `holiday-feast` to `madison-park-holiday-feast`. The Claude directory holds names made only of generic words for a reviewer, and names can't be changed after publishing.
- [x] **Display name** `Madison Park Holiday Feast` in both manifests (26 of 30 characters allowed for OpenAI).
- [x] **OpenAI interface fields:**
  - `shortDescription` cut to 28 of 30 characters
  - `capabilities` (required) set to `[]`
  - `logo` and `composerIcon` added
  - `websiteURL` set to madisonparkfoods.com
  - `longDescription` states the limitations and the data behavior
- [x] **Brand color contrast.** `#B5562A` is 4.85:1 against white and 3.32:1 against `#212121`; OpenAI asks for at least 2:1 on each.
- [x] **README in the plugin folder.** The Claude listing description needs at least 40 words; this one has five example prompts plus sections on what the plugin does and doesn't do (no code, no data collection, the one optional web check), troubleshooting, support, privacy and license.
- [x] **Plugin folder contents:**
  - only text files and PNG images, with no binary files that would be held for review
  - about 190 files (the limit is 512), each well under 256 KiB
  - no hooks, MCP servers, `userConfig` or commands, so nothing has to be stripped for OpenAI's skills-only upload
- [x] **Claude-specific wording.** No skill text refers to Claude by name, so it works as written on OpenAI.
- [x] **Official artwork.** `assets/logo.png` (512×512) and `assets/composer-icon.png` (256×256) are the Madison Park Foods emblem, taken from the logo banner on madisonparkfoods.com (`wp-content/uploads/MPD-Logo-Slider-var2.jpg`, 1200×800) and centered on a square white canvas. For a sharper icon, replace them with higher-resolution art from the original design files. Keep them square, at least 48×48, PNG/JPEG/WebP/SVG and under 5 MiB.
- [x] **OpenAI upload archive.** `python3 scripts/build_dist.py` builds `dist/plugin/madison-park-holiday-feast.zip`.
- [x] **Gemini CLI extension.** `gemini-extension.json` (name, version, description, `contextFileName`) and a short `GEMINI.md` with the skill list and food-safety guardrails sit in the plugin folder, so the shared `skills/` load as Gemini agent skills. `build_dist.py` builds `dist/gemini/madison-park-holiday-feast.zip` with the manifest at the archive root and fails if the manifest versions disagree. It hasn't been tested in Gemini CLI yet, because it isn't installed here.
- [x] **Local check.** `claude plugin validate .` and `claude plugin validate ./plugins/madison-park-holiday-feast` both pass.

## To do before submitting (you)

- [x] **Support, privacy and terms URLs.** `supportURL` is https://madisonparkfoods.com/contact/ and `privacyPolicyURL` is https://madisonparkfoods.com/privacy-policy/ (both checked live on 2026-12-04). madisonparkfoods.com has no terms page, so `termsOfServiceURL` and the README point to the plugin's `LICENSE` on GitHub, which serves as the terms of use. If you publish a terms page on the site later, switch both to it.
- [ ] **Legal review of `LICENSE`.** I drafted it as a starting point, not legal advice. On 2026-12-04 Gemini CLI was added to section 1, and section 2 gained a paragraph letting the directory operators (Anthropic, OpenAI, Google) host, scan, package and distribute the official listing. Have a lawyer confirm that wording.
- [x] **Promotional balance.** The Anthropic Software Directory Policy (section 4C) excludes software that "exists primarily as an advertising or promotional vehicle". On 2026-11-02 the knowledge base was trimmed back to product mentions that help the cook. Products appear only where a seasoning is used, with honest trade-offs in `16-madison-park-foods.md` and the `madison-park-pairing` skill. Keep it that way: cooking guidance first, products only where they help.
- [x] **OpenAI category.** Set to `Other` in `.codex-plugin/plugin.json` and `.agents/plugins/marketplace.json`. `Lifestyle` isn't allowed. OpenAI's submission-errors page lists the allowed values: Productivity, Creativity, Developer Tools, Business & Operations, Data & Analytics, Communication, Education & Research, Security, Finance, Healthcare, Travel, Entertainment, Other.
- [ ] **Gemini test prompt.** On 2026-12-04, Gemini CLI 0.72.0 installed `dist/gemini/madison-park-holiday-feast.zip` (unzipped) cleanly, and `gemini skills list` showed all eight skills. What's left is trying a prompt while signed in to Gemini.
- [ ] **Version.** Versions must be plain semantic versions such as `53.0.2`, with no `v` prefix, because OpenAI rejects anything else. Bump `version` in all three plugin manifests and in `.claude-plugin/marketplace.json` for any change after the first submission.
- [ ] **Commit and push** to `madisonparkfoods/turkey_ham_knowledge_base`, with this folder as the repository root.
- [ ] **Existing installs.** Anyone who installed the old `holiday-feast` from this marketplace has to uninstall it and install `madison-park-holiday-feast@holiday-feast-marketplace`. Skill commands are now `/madison-park-holiday-feast:<skill>`.

## Submitting to the Claude plugin directory

1. In the developer portal at https://claude.ai/directory/manage, select **Submit new**, then **Plugin bundle**.
2. For **Source**, enter the GitHub repository with the plugin path `dist/claude/madison-park-holiday-feast`. That's a Claude-only copy built by `build_dist.py`, with just the Claude manifest, listing icon, README, LICENSE and `SKILL.md` files. Each skill's `references/` keeps only the files its `SKILL.md` names, and `holiday-cooking-kb` keeps all 19. That holds the copy to about 325 KiB of text, because the directory refuses more than 500 KiB of non-image files from organizations that aren't Verified. The full set of eight copies came to about 720 KiB. `build_dist.py` fails if the copy goes over 500 KiB. The existing submission can't change its path, so it uses the `claude-directory` branch, where `plugins/madison-park-holiday-feast` is this copy. Regenerate that branch from `main` after each release. Don't submit `plugins/madison-park-holiday-feast`. On 2026-12-04 the directory refused version 53.0.3 from that folder with "Files outside the allowed list accepted only from Verified organizations". That folder also holds the OpenAI and Gemini manifests, `agents/openai.yaml`, `GEMINI.md`, `knowledge/` and the PNG artwork.
3. Select **Validate**. Fix every **Blocking** finding, push the fix, then select **Re-validate**.
4. Submit. The plugin goes through a security scan, and possibly a reviewer, before it lists. Agree to the Software Directory Terms when the portal asks.

## Submitting to the OpenAI plugin directory

1. The owning OpenAI organization needs verified individual or business identity. You need owner rights or **Apps Management** write access.
2. Run `python3 scripts/build_dist.py`, then go to https://platform.openai.com/plugins, choose **Create plugin**, then **Skills only**, and upload `dist/plugin/madison-park-holiday-feast.zip`.
3. Review the manifest that the portal generates (it fills in missing interface defaults), the listing fields and the country targeting. Then fix every scan result and complete the policy attestations.
4. Submit for OpenAI review. Skills-only plugins don't need test cases, a demo recording or reviewer credentials. Approval in the Claude directory doesn't carry over.

## Listing in the Gemini CLI extension gallery

There's no submission form. The gallery at https://geminicli.com/extensions crawls GitHub every day.

1. Make the repository public, and add the topic `gemini-cli-extension` in its **About** section.
2. Run `python3 scripts/build_dist.py`. Create a GitHub release with a tag matching the version (for example `v53.0.5` for version `53.0.5`), mark it **Latest**, and attach `dist/gemini/madison-park-holiday-feast.zip` as its only asset. The manifest has to be at the root of the repository or the release archive. Here it's one folder down, so the archive is what Gemini CLI uses.
3. The extension appears once it passes the gallery's validation, which isn't documented. Users install with `gemini extensions install https://github.com/madisonparkfoods/turkey_ham_knowledge_base`, and later releases reach them through `gemini extensions update`, which checks the Latest release rather than the `version` field.

## Custom GPT (GPT Store)

This is a separate listing, set up as in [`custom-gpt/README.md`](custom-gpt/README.md). A GPT Store listing needs a verified builder profile. Add the privacy policy URL to the GPT's configuration once you have one.

## Sources

- Claude plugin pre-submission checklist: https://claude.com/docs/plugins/pre-submission-checklist
- Anthropic Software Directory Policy: https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy
- OpenAI, submit a Claude plugin: https://developers.openai.com/plugins/guides/submit-claude-plugin
- OpenAI, plugin submission fields: https://developers.openai.com/plugins/deploy/submission
- OpenAI, plugin structure: https://developers.openai.com/plugins/build/plugins
- Gemini CLI extension reference: https://geminicli.com/docs/extensions/reference/
- Gemini CLI, releasing extensions: https://geminicli.com/docs/extensions/releasing/
