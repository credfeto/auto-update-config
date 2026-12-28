# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!--
Please ADD ALL Changes to the UNRELASED SECTION and not a specific release
-->

## [Unreleased]
### Security
- Pinned GitHub Actions to commit SHAs so upstream tag repointing cannot change executed code
### Added
- Added .ai-instructions with reminder to wire new environment variables into workflow env blocks
- Refactored Python scripts to use dependency injection and added pytest test suite
- Split test classes one-per-file; documented convention in ai/local/python-tests.instructions.md
- GitHubActionsTestLogger package to packages.json
- Sync src/BannedSymbols.txt (C# banned API list) to .NET repos
- Track 21 more NuGet packages in packages.json, including SkiaSharp and FunFair.Ethereum.Calls
- Tests for update_repo_settings and update_repo_actions_workflow_permissions

### Fixed
- Pass ALWAYS_COLLABORATORS secret to workflow so collaborator invites are actually sent
- Improved logging for collaborator invite step
- Fixed obsolete pylint options in super-linter config that caused lint-code check to fail
- Copy .yamllint.yml to all managed repos so yamllint does not use defaults and block commits
- Removed unnecessary flake8 F401 and F841 ignores that are no longer needed
- Removed unnecessary pylint suppressions that are no longer needed
- Fixed missing trailing newline in personal/repos.lst flagged by the end-of-file-fixer check
- Fixed build_personal.py to always write a trailing newline to personal/repos.lst
- build_personal.py writes personal/repos.lst in a stable case-insensitive URL order, ignoring .git
- Set persist-credentials on checkout steps and fix zizmor findings
- Corrected the checkout version comment in build_personal_repos workflow to the full version (#474)
- Removed duplicate cleanup keys from personal/templates.json
- Removed duplicate Credfeto.Database entry, keeping the one with version bumps enabled

### Changed
- Added obsolete on_new_pr.yml and greetings.yml workflows to personal cleanup list
- Use shared commit action instead of git-auto-commit-action in build_personal_repos workflow
- packages.json put in dependency order (FunFair per funfair/repos.lst) and the rule documented
- GitHub client tests share one recording client helper instead of duplicating it per file
### Deprecated
### Removed
- Removed unused branch protection enforcement code and its tests
- Removed the retired Credfeto.Random package from packages.json
- Removed obsolete packages.lst, superseded by packages.json
- Removed 70 packages no longer used by any live repo, including System.*, Polly and dead FunFair
- Removed deprecated ErikEJ.DacFX.TSQLSmellSCA from packages.json
### Deployment Changes

<!--
Releases that have at least been deployed to staging, BUT NOT necessarily released to live.  Changes should be moved from [Unreleased] into here as they are merged into the appropriate release branch
-->

## [0.0.0] - Project created