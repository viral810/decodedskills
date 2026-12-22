# Release checklist

1. Confirm the repository URL and public installation instructions are current.
2. Add and exercise at least one useful original skill before calling this a usable skill release.
3. Run `python3 scripts/validate.py`, `git diff --check`, and native validation where available. Use `claude plugin validate --strict plugins/engineering` when the installed version supports it. Public-directory checks are separate from native packaging validation.
4. Follow the [installed-host smoke procedure](evaluation/installation/README.md). Install from a clean clone in each claimed agent, restart, verify discovery, and run the fixed cases. Include explicit-only invocation and the deliberately failing fixture. Record the product, client version, package revision, route, and outcomes in the [installation record](validation/installation.md) and compatibility notes. Keep local-candidate and GitHub results separate; do not claim unpublished fixes are available remotely. Mark blocked checks explicitly.
5. Update the version in all three manifests for the affected plugin and add a dated changelog entry.
6. Review the diff for secrets, local paths, copied material, and unintended executable behavior.
7. Push to the intended public GitHub repository, tag the release, and publish release notes.
8. Submit marketplace listings separately where required. A repository marketplace is not an official marketplace listing.
