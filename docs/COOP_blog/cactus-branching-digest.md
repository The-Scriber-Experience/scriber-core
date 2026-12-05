# COOP Cactus Branching Model — Digest

> Condensed reference to the archived original; use the HTML when exact wording or examples matter.

- **Original:** “The Coop Cactus branching model,” COOP Blog.
- **Source:** `The Coop Cactus branching model · The COOP Blog.html`.
- **Purpose:** define a lightweight one-trunk development and release process aligned with SemVer.
- **Intended scale:** small to medium projects, a few developers, and potentially intermittent maintenance.
- **Caution:** branch names and example versions are illustrative; adapt the workflow to the repository's actual default branch.

## Core model

- Keep ordinary feature development on a single main trunk rather than maintaining long-lived parallel branches.
- Use short-lived feature branches when they improve review or isolation.
- Keep projects focused and split oversized systems into smaller, purpose-specific packages.
- Follow semantic versioning so users can distinguish breaking changes, features, and fixes.
- Keep changelog entries synchronized with behavior and release numbers.
- Add or update tests alongside the change whenever practical.
- Run tests before integration and repeat them after resolving merge conflicts.
- Merge completed work back to the trunk and remove the temporary feature branch.

## Unreleased development

- Start a focused branch from the current development trunk when needed.
- Implement additions, modifications, or removals without weakening existing contracts.
- Add tests and record the user-visible change under the appropriate changelog heading.
- Rebase or merge the current trunk into the branch before final integration.
- Resolve conflicts deliberately, then rerun the relevant test suite.
- Merge only after the feature and changelog are coherent.
- The next release includes changes already integrated on the trunk.

## Bug fixes for released versions

- Apply a maintenance fix to the supported release line rather than silently changing old tags.
- Describe the fix under the corresponding release entry in the changelog.
- Increment the patch component for a compatible bug fix.
- Commit the updated implementation, tests, changelog, and version consistently.
- Create a version-matching tag only after verification.
- Publish the tagged artifact through the repository's controlled release path.
- Keep the scope narrow so a hotfix does not accidentally accumulate new features.

## Creating a stable release

- Confirm development changes are operational and tests pass.
- Replace the pending-release changelog marker with the final version and date.
- Create a stable release line only when maintenance needs justify it.
- Set the package metadata to the release version and create a matching tag.
- Return development to the next version after the stable release is cut.
- Open a fresh unreleased changelog section for subsequent work.
- Ensure the default branch and release branch roles are clear to contributors.

## Applying this in scriber-core

- Follow the repository's documented trunk strategy and avoid creating branches or tags unless authorized.
- Keep phase commits separate when the release owner requests them, but do not commit autonomously.
- Treat `src/eigenscribe/__init__.py` as the runtime version source and synchronize `pyproject.toml`.
- Validate the base install, all-extras tests, and built wheel before release.
- Push and tag the matching release version only when explicitly authorized; the publishing workflow will handle release artifacts.