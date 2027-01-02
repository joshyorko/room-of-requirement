# Changelog

## [1.22.0](https://github.com/joshyorko/room-of-requirement/compare/v1.21.3...v1.22.0) (2027-01-02)


### ✨ Features

* add Ubuntu 26.04 T3OS systemd image ([#657](https://github.com/joshyorko/room-of-requirement/issues/657)) ([02663de](https://github.com/joshyorko/room-of-requirement/commit/02663de601fa5f83e822ad72e37a6c0dc336f80c))


### 🐛 Bug Fixes

* attest a compact SBOM so ubuntu-t3os can be promoted ([#658](https://github.com/joshyorko/room-of-requirement/issues/658)) ([60fbfff](https://github.com/joshyorko/room-of-requirement/commit/60fbfffff6eac506faf61a7cacc1725d70f07d93))
* **wolfi:** restore rootless Podman CPU limits and use native Docker packages ([#651](https://github.com/joshyorko/room-of-requirement/issues/651)) ([52bb1ad](https://github.com/joshyorko/room-of-requirement/commit/52bb1ada86897f08806157d789d272462f7e152b))

## [1.21.3](https://github.com/joshyorko/room-of-requirement/compare/v1.21.2...v1.21.3) (2026-12-18)


### 🐛 Bug Fixes

* ensure Copilot OpenSSL runtime is available in all images ([#635](https://github.com/joshyorko/room-of-requirement/issues/635)) ([839e6c7](https://github.com/joshyorko/room-of-requirement/commit/839e6c7762a1c08d358bb8babc9b682e52fef991))
* keep Wolfi Docker smoke fixtures outside /tmp ([#625](https://github.com/joshyorko/room-of-requirement/issues/625)) ([bf59736](https://github.com/joshyorko/room-of-requirement/commit/bf5973646ccfbe039da1fe1292429ea9877adafa))

## [1.21.2](https://github.com/joshyorko/room-of-requirement/compare/v1.21.1...v1.21.2) (2026-11-21)


### 🐛 Bug Fixes

* install Python for the Wolfi Homebrew smoke probe ([#584](https://github.com/joshyorko/room-of-requirement/issues/584)) ([57449c2](https://github.com/joshyorko/room-of-requirement/commit/57449c2d4c6442b58d4754fb03c72bfd733a1b6a))

## [1.21.1](https://github.com/joshyorko/room-of-requirement/compare/v1.21.0...v1.21.1) (2026-11-11)


### 🐛 Bug Fixes

* remove fizzy symphony from ror brew checks ([b4d0122](https://github.com/joshyorko/room-of-requirement/commit/b4d01226721c9d6368e8aa5f12c0b530eaad4a9c))

## [1.21.0](https://github.com/joshyorko/room-of-requirement/compare/v1.20.8...v1.21.0) (2026-11-09)


### ✨ Features

* **wolfi:** add opt-in systemd user-service image ([#554](https://github.com/joshyorko/room-of-requirement/issues/554)) ([ca37c5e](https://github.com/joshyorko/room-of-requirement/commit/ca37c5e4099e001a94c2f5f3bb8c5e2888c1dd42))

## [1.20.8](https://github.com/joshyorko/room-of-requirement/compare/v1.20.7...v1.20.8) (2026-10-30)


### 🐛 Bug Fixes

* replace unavailable tldr formula with tealdeer ([cde32e7](https://github.com/joshyorko/room-of-requirement/commit/cde32e79488343bece89aa4fb933438bc130d245))
* **wolfi:** provision rootless krun KVM group access ([d033714](https://github.com/joshyorko/room-of-requirement/commit/d033714b3196c65386201a1848d8fb2a897e42cd))
* **wolfi:** require patched Ruby packages for critical CVEs ([#525](https://github.com/joshyorko/room-of-requirement/issues/525)) ([2b23e85](https://github.com/joshyorko/room-of-requirement/commit/2b23e853c9100c5f761e40e640eb7c2b8813c082))

## [1.20.7](https://github.com/joshyorko/room-of-requirement/compare/v1.20.6...v1.20.7) (2026-10-23)


### 🐛 Bug Fixes

* **ci:** repair Cosign regression and verify patched Node builds ([#515](https://github.com/joshyorko/room-of-requirement/issues/515)) ([2d98423](https://github.com/joshyorko/room-of-requirement/commit/2d984237bb47d3598a8ee91ed38a587f263325b6))

## [1.20.6](https://github.com/joshyorko/room-of-requirement/compare/v1.20.5...v1.20.6) (2026-10-13)


### 🐛 Bug Fixes

* migrate Azure CLI Brewfile entry to cask ([#485](https://github.com/joshyorko/room-of-requirement/issues/485)) ([d494d86](https://github.com/joshyorko/room-of-requirement/commit/d494d864755dc0617737eef551745ba8e2650bbe))
* rebuild container tools with patched Go dependencies ([#484](https://github.com/joshyorko/room-of-requirement/issues/484)) ([9707a11](https://github.com/joshyorko/room-of-requirement/commit/9707a11db794e41e0dc50bf3705933e78f799e51))
* reduce SBOM file metadata for attestation uploads ([#487](https://github.com/joshyorko/room-of-requirement/issues/487)) ([eab8de4](https://github.com/joshyorko/room-of-requirement/commit/eab8de4205b49c84968af324269ea3f9a1d0a2e8))

## [1.20.5](https://github.com/joshyorko/room-of-requirement/compare/v1.20.4...v1.20.5) (2026-10-02)


### 🐛 Bug Fixes

* refresh image dependencies in pull requests ([#454](https://github.com/joshyorko/room-of-requirement/issues/454)) ([2cedf8c](https://github.com/joshyorko/room-of-requirement/commit/2cedf8c2f6ecb8b1efbb0e93c979e670afa90dd6))

## [1.20.4](https://github.com/joshyorko/room-of-requirement/compare/v1.20.3...v1.20.4) (2026-09-15)


### 🐛 Bug Fixes

* refresh published image dependencies ([68c6dad](https://github.com/joshyorko/room-of-requirement/commit/68c6dad47500955a3cd8023750071e44b7b25ee9))

## [1.20.3](https://github.com/joshyorko/room-of-requirement/compare/v1.20.2...v1.20.3) (2026-09-11)


### 🐛 Bug Fixes

* serialize release preparation after image verification ([#426](https://github.com/joshyorko/room-of-requirement/issues/426)) ([ead5fe0](https://github.com/joshyorko/room-of-requirement/commit/ead5fe0802acfcc3c2d460be355c35139a56297c))

## [1.20.2](https://github.com/joshyorko/room-of-requirement/compare/v1.20.1...v1.20.2) (2026-09-11)


### 🐛 Bug Fixes

* support Ghostty terminals across all image streams ([#424](https://github.com/joshyorko/room-of-requirement/issues/424)) ([1d2b0b5](https://github.com/joshyorko/room-of-requirement/commit/1d2b0b5ba1deeef9c3ba8230f22dff270806c256))

## [1.20.1](https://github.com/joshyorko/room-of-requirement/compare/v1.20.0...v1.20.1) (2026-09-07)


### 🐛 Bug Fixes

* align Cosign CI and bound signing jobs ([35802a3](https://github.com/joshyorko/room-of-requirement/commit/35802a334855c1881f87a5705d7a182f7c1606c9))
* align Cosign CI and bound signing jobs ([bafe4cf](https://github.com/joshyorko/room-of-requirement/commit/bafe4cfa748a5d6780f8ab7a157cbbd86d7d4328))
* keep Cosign verification payloads out of CI logs ([ff8c5d4](https://github.com/joshyorko/room-of-requirement/commit/ff8c5d41253bba4f5c47cade7fd8883822cbd473))
* keep Cosign verification payloads out of CI logs ([2eef195](https://github.com/joshyorko/room-of-requirement/commit/2eef195840da3e010f1b8e4426581cb3f159b408))
* register Brewfile taps before maintenance validation ([80328c9](https://github.com/joshyorko/room-of-requirement/commit/80328c96e699bc700737bae0685ebdf17afdcf92))
* register Brewfile taps before maintenance validation ([694dce2](https://github.com/joshyorko/room-of-requirement/commit/694dce22ffa30cbf92f7bee661c89c8b290a42b3))

## [1.20.0](https://github.com/joshyorko/room-of-requirement/compare/v1.19.2...v1.20.0) (2026-09-07)


### ✨ Features

* build feature-aware candidates and execute CI runtime contracts ([5c66867](https://github.com/joshyorko/room-of-requirement/commit/5c6686783eff3cbb82b35f6a4b70b3ae31fed9c2))
* gate shared image and release publication on verified digests ([80b4bf5](https://github.com/joshyorko/room-of-requirement/commit/80b4bf521872f5c6863835920e36d8baab2f99a8))


### 🐛 Bug Fixes

* accept Grype zero-value fix metadata ([f761102](https://github.com/joshyorko/room-of-requirement/commit/f761102ab45bdd6a9dcb65506d21016f63879e85))
* address CodeQL review comments ([b557a5c](https://github.com/joshyorko/room-of-requirement/commit/b557a5c4d40fa6aaac1ca9f0cbad873e98684a1e))
* bind scan and publication gates to candidate subjects ([6e648ef](https://github.com/joshyorko/room-of-requirement/commit/6e648eff36c3d71f0e062f1882946b6da064f326))
* enforce explicit CI scan and promotion policy ([633b378](https://github.com/joshyorko/room-of-requirement/commit/633b378c7fa95efdb6bc7140a865c0478add3605))
* execute maintained runtime regressions in CI ([bde0c84](https://github.com/joshyorko/room-of-requirement/commit/bde0c84cd1caefc11bed17afb7a55a2d2d7313d4))
* expose project runtimes during hydration ([0b50571](https://github.com/joshyorko/room-of-requirement/commit/0b505717f5147059a07f9d824b66048d7873c12a))
* grant candidate access to disposable template workspace ([b52130c](https://github.com/joshyorko/room-of-requirement/commit/b52130cc6dff0cc7f00ed5ef0aa6831b992bb617))
* harden maintenance updater contracts ([791c735](https://github.com/joshyorko/room-of-requirement/commit/791c7356994c9747f1f969609893d023d770cdc7))
* honor project setup and nested Docker storage ([7731c12](https://github.com/joshyorko/room-of-requirement/commit/7731c12a96b308a80e359772de9fdd3c6dc09164))
* isolate the Wolfi Docker image probe ([5da72a2](https://github.com/joshyorko/room-of-requirement/commit/5da72a2006085111b7cfe16ba793ff0474e2148c))
* keep Docker dry-run configuration in memory ([e89f702](https://github.com/joshyorko/room-of-requirement/commit/e89f7023904c472d9093eaa4c03768082703a86f))
* keep seed links at exact destinations ([5a54099](https://github.com/joshyorko/room-of-requirement/commit/5a54099c6b2940d8909b8d97cf2c6e518c3a4557))
* make project hydration deterministic ([82832af](https://github.com/joshyorko/room-of-requirement/commit/82832af4048c1197316b30a0be661efbc55dc6e3))
* persist and verify candidate build metadata through the CLI ([d0fa0e7](https://github.com/joshyorko/room-of-requirement/commit/d0fa0e79122672b5fa03e78a3aefdb29ebb06ee0))
* preserve isolated runtime storage ([b0dc76a](https://github.com/joshyorko/room-of-requirement/commit/b0dc76ab5101faa7c0f40050668362c48c260ccf))
* preserve runtime state and verify image publication ([13daf4f](https://github.com/joshyorko/room-of-requirement/commit/13daf4f16e6fa60a284d52c542d9bd5543007229))
* provision just for hosted runtime regressions ([5aba416](https://github.com/joshyorko/room-of-requirement/commit/5aba416aa44b01c81e4dc01faabab1d1c848eda8))
* reuse starter image Docker feature ([32342c9](https://github.com/joshyorko/room-of-requirement/commit/32342c9fc97282a3adda8731803cf34550bd7018))
* seed persistent homes without clobbering ([3c70ebf](https://github.com/joshyorko/room-of-requirement/commit/3c70ebfca95115381dc132e2728932dba1c49678))
* validate Docker daemon readiness ([7a45a34](https://github.com/joshyorko/room-of-requirement/commit/7a45a349b1284c23ec63e01700e4980bda4d8909))
* validate images with declared storage and user contracts ([34da087](https://github.com/joshyorko/room-of-requirement/commit/34da087f9ea7fd36337da9de1118efe17af0eb05))
* verify pinned SLSA provenance using its legacy format ([42dd770](https://github.com/joshyorko/room-of-requirement/commit/42dd770e581430684998c4d7cec4e399f48522a3))


### 📚 Documentation

* align development guidance with canonical image sources ([b839592](https://github.com/joshyorko/room-of-requirement/commit/b8395924f547f4f7f32841778c6fcb2d61daedc5))
* record approved audit remediation plan ([5f5ddbf](https://github.com/joshyorko/room-of-requirement/commit/5f5ddbfb39a60452a484cf6899de2fefa59ea63c))

## [1.19.2](https://github.com/joshyorko/room-of-requirement/compare/v1.19.1...v1.19.2) (2026-08-28)


### 🐛 Bug Fixes

* persist vscode home across DevPod recreation ([1ed4588](https://github.com/joshyorko/room-of-requirement/commit/1ed45881a42b320808dcf9cbda5db133d89edc97))
* persist vscode home across DevPod recreation ([b0404a8](https://github.com/joshyorko/room-of-requirement/commit/b0404a85ee245ba8879b688acf91a9586dc53ccf))

## [1.19.1](https://github.com/joshyorko/room-of-requirement/compare/v1.19.0...v1.19.1) (2026-08-16)


### 🐛 Bug Fixes

* wait for wolfi podman runtime ([48ee82c](https://github.com/joshyorko/room-of-requirement/commit/48ee82c0b39e15c9612c98067e63b06dab276b4c))
* wait for Wolfi Podman runtime readiness ([a90b6b4](https://github.com/joshyorko/room-of-requirement/commit/a90b6b4137c5c3df26481a420166a7420a8901b5))

## [1.19.0](https://github.com/joshyorko/room-of-requirement/compare/v1.18.3...v1.19.0) (2026-08-16)


### ✨ Features

* add rootless podman to wolfi devcontainer ([0ea75ab](https://github.com/joshyorko/room-of-requirement/commit/0ea75abe8753cbaac662b7ddb8887ad7ebcf67bd))
* add rootless Podman to Wolfi devcontainer ([6d61c77](https://github.com/joshyorko/room-of-requirement/commit/6d61c77302a2f21c0f012476d19bbd10d83fa00b))


### 🐛 Bug Fixes

* derive wolfi podman runtime directory ([eb1efcf](https://github.com/joshyorko/room-of-requirement/commit/eb1efcf614c59d39bb2b52dae23a22ae6bdfbc93))
* derive Wolfi Podman runtime directory in CI ([75b18db](https://github.com/joshyorko/room-of-requirement/commit/75b18db1ed2694369739293ade49e015d77ecaff))
* harden Wolfi Podman verification ([060ee2e](https://github.com/joshyorko/room-of-requirement/commit/060ee2ed9960ba784fa64fb6482d0941f4e3ad80))


### 📚 Documentation

* design Wolfi Podman support ([02a4cf9](https://github.com/joshyorko/room-of-requirement/commit/02a4cf99302387ca95ddfcaf1fc5cc6d622f90fb))

## [1.18.3](https://github.com/joshyorko/room-of-requirement/compare/v1.18.2...v1.18.3) (2026-07-22)


### 🐛 Bug Fixes

* use nftables for Wolfi Docker networking ([#309](https://github.com/joshyorko/room-of-requirement/issues/309)) ([cc5735d](https://github.com/joshyorko/room-of-requirement/commit/cc5735d90d697ba273b8b955bac93788b24bfb24))

## [1.18.2](https://github.com/joshyorko/room-of-requirement/compare/v1.18.1...v1.18.2) (2026-07-13)


### 🐛 Bug Fixes

* preserve RCC release tag prefix ([9e9d608](https://github.com/joshyorko/room-of-requirement/commit/9e9d608be1f77181dc02bc523148245682a3f517))

## [1.18.1](https://github.com/joshyorko/room-of-requirement/compare/v1.18.0...v1.18.1) (2026-07-03)


### 🐛 Bug Fixes

* harden github actions publishing ([558e6fc](https://github.com/joshyorko/room-of-requirement/commit/558e6fc4827a1b9ca1a1b12d7380838618b21169))
* use workflow token for rcc maintenance ([aa0c8d2](https://github.com/joshyorko/room-of-requirement/commit/aa0c8d22edf17758e051f74268ffaaf8838cfc39))
* validate sparse tap brewfile entries ([0ed8844](https://github.com/joshyorko/room-of-requirement/commit/0ed8844a287fb5efb4e8dac7b917c795fba62d11))

## [1.18.0](https://github.com/joshyorko/room-of-requirement/compare/v1.17.4...v1.18.0) (2026-06-10)


### ✨ Features

* integrate Conda package fetching into DownloadsUpdater and update uv dependency source ([7601de8](https://github.com/joshyorko/room-of-requirement/commit/7601de82d81ffd35ab15455ec1ac5f40c60c5107))


### 🐛 Bug Fixes

* correct RCC version format in maintenance workflow ([687ab58](https://github.com/joshyorko/room-of-requirement/commit/687ab584a3e9d8651800253bf749bc4b4062839e))
* improve RCC installation script with dynamic version handling and error checking ([28ad7b3](https://github.com/joshyorko/room-of-requirement/commit/28ad7b390e74f210b2900ae23b9cced601bcf533))
* update RCC installation path to version 18.17.6 in maintenance workflow ([bbd2621](https://github.com/joshyorko/room-of-requirement/commit/bbd26214d00b8ed665edbdcd897b78cb183018b6))
* update uv dependency to 0.11.20 and add tap skipping logic in Brewfile validation ([258f64c](https://github.com/joshyorko/room-of-requirement/commit/258f64cda5c9953a9d40c250dc02764f9d5b75f1))

## [1.17.4](https://github.com/joshyorko/room-of-requirement/compare/v1.17.3...v1.17.4) (2026-06-05)


### 🐛 Bug Fixes

* restore Docker in published devcontainers ([2e755fa](https://github.com/joshyorko/room-of-requirement/commit/2e755fab8409cd1a992fb1dff99998d1d723d47c))
* stabilize Docker contract verification ([286ed90](https://github.com/joshyorko/room-of-requirement/commit/286ed90934cbdd7e37bed1016596ed5749515cfa))

## [1.17.3](https://github.com/joshyorko/room-of-requirement/compare/v1.17.2...v1.17.3) (2026-05-30)


### 🐛 Bug Fixes

* harden devcontainer CVE scanning ([5b49ede](https://github.com/joshyorko/room-of-requirement/commit/5b49edec51478d244c4741e19d310814989b77f5))

## [1.17.2](https://github.com/joshyorko/room-of-requirement/compare/v1.17.1...v1.17.2) (2026-05-30)


### 🐛 Bug Fixes

* narrow PatchRaptor custom managers ([a0cfdb7](https://github.com/joshyorko/room-of-requirement/commit/a0cfdb7705d162e77cf97f04e68d1cc7d9dc32dd))

## [1.17.1](https://github.com/joshyorko/room-of-requirement/compare/v1.17.0...v1.17.1) (2026-05-29)


### 🐛 Bug Fixes

* harden DinD storage for DevPod ([e8c8c23](https://github.com/joshyorko/room-of-requirement/commit/e8c8c23991180b413f957e4037792731267ae66a))
* update RCC version to v18.17.4 in maintenance workflow ([3d7dd8d](https://github.com/joshyorko/room-of-requirement/commit/3d7dd8d5bcfc30345fa88c79fdf9e64c5c4ba88c))

## [1.17.0](https://github.com/joshyorko/room-of-requirement/compare/v1.16.0...v1.17.0) (2026-05-23)


### ✨ Features

* add multi-base devcontainer factory ([6acf39b](https://github.com/joshyorko/room-of-requirement/commit/6acf39b967a7a142b4d6d1cc67b2aee81e31582c)), closes [#219](https://github.com/joshyorko/room-of-requirement/issues/219)


### 🐛 Bug Fixes

* avoid wolfi apk wrapper shellcheck warning ([0228b21](https://github.com/joshyorko/room-of-requirement/commit/0228b21e68c8dc3641a6ad61bdc5e597b32f2141))

## [1.16.0](https://github.com/joshyorko/room-of-requirement/compare/v1.15.0...v1.16.0) (2026-05-01)


### ✨ Features

* add fizzy-cli and fizzy-popper to Brewfile and update README ([ed6f20e](https://github.com/joshyorko/room-of-requirement/commit/ed6f20e54f7e64395f8ace7fcdbe9a875f3edb39))

## [1.15.0](https://github.com/joshyorko/room-of-requirement/compare/v1.14.0...v1.15.0) (2026-04-25)


### ✨ Features

* add bubblewrap to system packages in Dockerfile ([a7e00e6](https://github.com/joshyorko/room-of-requirement/commit/a7e00e632865e0af434c78b7da809f2c07420fe7))

## [1.14.0](https://github.com/joshyorko/room-of-requirement/compare/v1.13.0...v1.14.0) (2026-04-19)


### ✨ Features

* update Dockerfile to use upstream Docker CLI binary for improved security ([67bfd1f](https://github.com/joshyorko/room-of-requirement/commit/67bfd1f760886d78380ad5b93130e7d92e40759b))


### 🐛 Bug Fixes

* automate docker cli pin refresh and tool upgrades ([95aa1bf](https://github.com/joshyorko/room-of-requirement/commit/95aa1bf540bcd5f8d6ad1b6d5963bb96af5c7304))
* scope docker cli CVE scan workaround ([19abf52](https://github.com/joshyorko/room-of-requirement/commit/19abf5295ac90385239397be32111d8cc876fad6))

## [1.13.0](https://github.com/joshyorko/room-of-requirement/compare/v1.12.1...v1.13.0) (2026-04-17)


### ✨ Features

* enhance DevContainer setup with curated Brewfile validation and runtime hydration ([0a90624](https://github.com/joshyorko/room-of-requirement/commit/0a906241755ba9a6def21d96e20c22c6e4d55980))

## [1.12.1](https://github.com/joshyorko/room-of-requirement/compare/v1.12.0...v1.12.1) (2026-04-17)


### ♻️ Refactoring

* update core tools in Brewfile and documentation ([26f9ca4](https://github.com/joshyorko/room-of-requirement/commit/26f9ca478f154116f6e3fe7c270e71bfe5034ac1))

## [1.12.0](https://github.com/joshyorko/room-of-requirement/compare/v1.11.1...v1.12.0) (2026-03-18)


### ✨ Features

* add t3code-cli-main to Brewfile for enhanced tooling ([a1c3127](https://github.com/joshyorko/room-of-requirement/commit/a1c312729104ac66fa22b2289649880d4e993771))

## [1.11.1](https://github.com/joshyorko/room-of-requirement/compare/v1.11.0...v1.11.1) (2026-03-18)


### 🐛 Bug Fixes

* update Python version in mise configuration to 3.15.0 ([8e36a4d](https://github.com/joshyorko/room-of-requirement/commit/8e36a4d5ed19faf419629ac26533a5bcdcec1663))

## [1.11.0](https://github.com/joshyorko/room-of-requirement/compare/v1.10.4...v1.11.0) (2026-03-07)


### ✨ Features

* enhance Dockerfile and Brewfiles for improved tooling and Ruby support ([9b514fa](https://github.com/joshyorko/room-of-requirement/commit/9b514fa0020f448b91925fc75982037b7bbcd8b2))

## [1.10.4](https://github.com/joshyorko/room-of-requirement/compare/v1.10.3...v1.10.4) (2026-03-03)


### 🐛 Bug Fixes

* **build-image:** make SBOM attestation resilient to Rekor outages ([59ad32e](https://github.com/joshyorko/room-of-requirement/commit/59ad32efcdf15eb594a9b1b2b914c229598493cb))

## [1.10.3](https://github.com/joshyorko/room-of-requirement/compare/v1.10.2...v1.10.3) (2026-02-22)


### 🐛 Bug Fixes

* run npm update via mise exec during image build ([8cb3237](https://github.com/joshyorko/room-of-requirement/commit/8cb3237c1d77d52d24166beaeb420cf41c3eb873))

## [1.10.2](https://github.com/joshyorko/room-of-requirement/compare/v1.10.1...v1.10.2) (2026-02-22)


### 🔒 Security

* remediate devcontainer scanner findings ([63c151b](https://github.com/joshyorko/room-of-requirement/commit/63c151b81dc1dd1a31c3faedc43ab0c3578abf55))

## [1.10.1](https://github.com/joshyorko/room-of-requirement/compare/v1.10.0...v1.10.1) (2026-02-22)


### 🐛 Bug Fixes

* release ruby/rails container updates ([ec3a7f5](https://github.com/joshyorko/room-of-requirement/commit/ec3a7f580319bd82db3b45f4918eea5059f306f6))

## [1.10.0](https://github.com/joshyorko/room-of-requirement/compare/v1.9.0...v1.10.0) (2026-02-12)


### ✨ Features

* add ROR_DOCKER_BACKEND environment variable for flexible Docker backend selection ([07d4b6d](https://github.com/joshyorko/room-of-requirement/commit/07d4b6d3d2a71968b2aa8d1d720737bcd9782f59))
* enhance Docker-in-Docker setup with docker-dind-compat and improve entrypoint logging ([9052626](https://github.com/joshyorko/room-of-requirement/commit/9052626569b31b14393d127578f12ecd059a7e37))
* link Docker socket to conventional path for new exec sessions in entrypoint ([b4f12d7](https://github.com/joshyorko/room-of-requirement/commit/b4f12d73849b102937a59181da593087ecd6d306))

## [1.9.0](https://github.com/joshyorko/room-of-requirement/compare/v1.8.0...v1.9.0) (2026-02-12)


### ✨ Features

* enhance vulnerability scanning and reporting in build workflow; add new CVEs to ignore list ([e5ea67f](https://github.com/joshyorko/room-of-requirement/commit/e5ea67f629d242a29f84d471812056a0230c974f))

## [1.8.0](https://github.com/joshyorko/room-of-requirement/compare/v1.7.0...v1.8.0) (2026-02-12)


### ✨ Features

* update maintenance robot configuration and tasks for improved functionality ([dc9dc9a](https://github.com/joshyorko/room-of-requirement/commit/dc9dc9ae0803d1742715cd97298ed880ba3c974e))


### 🐛 Bug Fixes

* ensure proper permissions for user directories in entrypoint and update README with zsh history guidance ([2f5d411](https://github.com/joshyorko/room-of-requirement/commit/2f5d4114c2a769799af6171eb5e63c7a68b8cde5))

## [1.7.0](https://github.com/joshyorko/room-of-requirement/compare/v1.6.0...v1.7.0) (2026-02-01)


### ✨ Features

* add zsh completion support for rcc command ([fe72367](https://github.com/joshyorko/room-of-requirement/commit/fe72367e842f59c2e0650c98334dae2cb3e01edf))


### 🐛 Bug Fixes

* ensure .vscode/ entry in .gitignore has a newline at the end ([4ccb2d4](https://github.com/joshyorko/room-of-requirement/commit/4ccb2d48ff02f0ece241c1053a87e8e81163ec3a))


### ♻️ Refactoring

* remove outdated speckit commands and templates ([e873b46](https://github.com/joshyorko/room-of-requirement/commit/e873b461e6fdd05f9a89d295b728ce1223351570))

## [1.6.0](https://github.com/joshyorko/room-of-requirement/compare/v1.5.0...v1.6.0) (2026-01-23)


### ✨ Features

* bake brew tools + instant mise runtime startup ([#126](https://github.com/joshyorko/room-of-requirement/issues/126)) ([6124c71](https://github.com/joshyorko/room-of-requirement/commit/6124c71da703dd8037f8d4eac3ce04f5d4bb93de))

## [1.5.0](https://github.com/joshyorko/room-of-requirement/compare/v1.4.3...v1.5.0) (2026-01-22)


### ✨ Features

* add action-server to ror Brewfile ([751e45b](https://github.com/joshyorko/room-of-requirement/commit/751e45bfee0c89049123b354d38ef8ad9329eb29))
* add mise configuration and update post-create command for tool versions ([e45c42c](https://github.com/joshyorko/room-of-requirement/commit/e45c42ca85e07785fc11921f1a938ad2f8c2ac43))


### 🐛 Bug Fixes

* migrate mise aliases to current format ([#121](https://github.com/joshyorko/room-of-requirement/issues/121)) ([302d297](https://github.com/joshyorko/room-of-requirement/commit/302d29758d6d86ae3265526705eeafad0585c3e2))
* prevent gcompat installation in Docker setup for Wolfi OS ([a899618](https://github.com/joshyorko/room-of-requirement/commit/a899618d82d6cd27e54ae802d2e3b94a5b774473))
* remove mise aliases due to conflicting deprecation warnings ([e46cee7](https://github.com/joshyorko/room-of-requirement/commit/e46cee7fdef16d667e890f7faed3f4114da51605))
* update mise.toml for improved configuration and organization ([d032f8f](https://github.com/joshyorko/room-of-requirement/commit/d032f8f1c879ff9a15a1b9d6a487644787d12162))
* update RCC version to v18.16.0 in maintenance workflow ([c98f37a](https://github.com/joshyorko/room-of-requirement/commit/c98f37a1da0e5acce8a43813fb86c31a00aa1fb4))
* update uv package version to 0.9.26 in conda.yaml ([43f1dea](https://github.com/joshyorko/room-of-requirement/commit/43f1dea0d66fad0fd86475a4a646c609dc57338f))

## [1.4.3](https://github.com/joshyorko/room-of-requirement/compare/v1.4.2...v1.4.3) (2026-01-11)


### 🐛 Bug Fixes

* install core shell tools directly in Docker image for faster startup ([5386c56](https://github.com/joshyorko/room-of-requirement/commit/5386c56d8569573ad3097209b4d9e338b152c96c))

## [1.4.2](https://github.com/joshyorko/room-of-requirement/compare/v1.4.1...v1.4.2) (2026-01-09)


### 🐛 Bug Fixes

* remove gcompat from apk world file via lifecycle hooks ([#115](https://github.com/joshyorko/room-of-requirement/issues/115)) ([4c877da](https://github.com/joshyorko/room-of-requirement/commit/4c877da4961b1fb013f632379a71c4714ac389f6))

## [1.4.1](https://github.com/joshyorko/room-of-requirement/compare/v1.4.0...v1.4.1) (2026-01-07)


### 🐛 Bug Fixes

* ensure /var/run has 755 permissions for Docker socket access ([48172ea](https://github.com/joshyorko/room-of-requirement/commit/48172eaf24c2abb8598da7930588a8bbb88ab85a))
* start Wolfi dockerd on Codespaces when host socket unavailable ([5977c2b](https://github.com/joshyorko/room-of-requirement/commit/5977c2bdcdb0699bec45a263f59e71792625c9b7))

## [1.4.0](https://github.com/joshyorko/room-of-requirement/compare/v1.3.4...v1.4.0) (2026-01-06)


### ✨ Features

* implement entrypoint wrapper for Docker-in-Docker support and remove permissions fix script ([09cd51e](https://github.com/joshyorko/room-of-requirement/commit/09cd51e8b11d317fd8380e5666ff70564cc0652f))


### 🐛 Bug Fixes

* adjust user context in Dockerfile for Docker-in-Docker compatibility ([efcd823](https://github.com/joshyorko/room-of-requirement/commit/efcd82322b4b41aa016f0f42c64d9445310f89de))


### ♻️ Refactoring

* optimize Dockerfile and scripts for reduced image size and on-demand tool installation ([508ab40](https://github.com/joshyorko/room-of-requirement/commit/508ab40eb940b179f8136ef7f396a98d93e65455))

## [1.3.4](https://github.com/joshyorko/room-of-requirement/compare/v1.3.3...v1.3.4) (2026-01-06)


### 🐛 Bug Fixes

* update Dockerfile and scripts for improved shell configuration and Docker permissions ([f924c85](https://github.com/joshyorko/room-of-requirement/commit/f924c853a0b738c47fca5fd7453c577952d2096b))

## [1.3.3](https://github.com/joshyorko/room-of-requirement/compare/v1.3.2...v1.3.3) (2026-01-05)


### 🐛 Bug Fixes

* Update Brewfile paths for persistence and improve fallback logic in justfile ([0fae8b1](https://github.com/joshyorko/room-of-requirement/commit/0fae8b1d206738e61b126dc8f7dc71c837e0c1aa))

## [1.3.2](https://github.com/joshyorko/room-of-requirement/compare/v1.3.1...v1.3.2) (2026-01-05)


### 🐛 Bug Fixes

* Switch to root user for system operations and update packages to address security vulnerabilities ([b42ebbb](https://github.com/joshyorko/room-of-requirement/commit/b42ebbbbebc2ecfda52d5fc27ebb257578f8219f))
* Update SLSA generator reference to use semantic version tag and adjust allowlist configuration ([2b357f0](https://github.com/joshyorko/room-of-requirement/commit/2b357f055f4b7ee61561738e0178cbbb12804d2f))

## [1.3.1](https://github.com/joshyorko/room-of-requirement/compare/v1.3.0...v1.3.1) (2026-01-05)


### 🐛 Bug Fixes

* Remove unused subproject reference ([6f6a89c](https://github.com/joshyorko/room-of-requirement/commit/6f6a89c5b765a3ee5d88f3f9387fb625b156587e))
* Update Homebrew environment variables and PATH for improved tool accessibility ([f639230](https://github.com/joshyorko/room-of-requirement/commit/f6392301581c737ee4af65b22a5ea1697b7f2408))
* Update Playwright installation instructions and remove obsolete commands ([71c115e](https://github.com/joshyorko/room-of-requirement/commit/71c115e844785c00b1bafccd9ba5bad2f242bee2))

## [1.3.0](https://github.com/joshyorko/room-of-requirement/compare/v1.2.2...v1.3.0) (2026-01-03)


### ✨ Features

* Add CodeQL workflow for security vulnerability scanning and update Dockerfile for npm and package security ([9792dae](https://github.com/joshyorko/room-of-requirement/commit/9792dae2bc5d730e4922537c04ed5268032545ac))
* Update GitHub Actions workflows and maintenance scripts for improved version pinning and SHA handling ([cbbe87a](https://github.com/joshyorko/room-of-requirement/commit/cbbe87a61ea11a1dc5817b98acc33bbe4161f99e))


### 🐛 Bug Fixes

* Add vulnerability ignore rules for npm tar package and BusyBox ([173765d](https://github.com/joshyorko/room-of-requirement/commit/173765d19d99f0d9fb7793798a7c08448eac402e))
* Refactor output handling to use heredoc for multi-line JSON in build process ([6e934c1](https://github.com/joshyorko/room-of-requirement/commit/6e934c1056b0e02f1aea5cf0baeaa1f5dbca8396))
* Update build-image workflow to trigger on merged PRs and refine path conditions ([554c7c9](https://github.com/joshyorko/room-of-requirement/commit/554c7c9d2f1ba2ba4dd11f9454c0bc40fb73e090))
* Update CodeQL workflow to scan Python code and GitHub Actions ([35e72b1](https://github.com/joshyorko/room-of-requirement/commit/35e72b10b6e6018eb81eb7c21ee0f2eea80a9517))
* Update GitHub Actions cleanup action version and add it to allowlist ([5ba1c83](https://github.com/joshyorko/room-of-requirement/commit/5ba1c8361955affcc1604c5116efdde713fb8660))
* Update GitHub Actions workflows to pin action versions and improve SHA handling ([cab092c](https://github.com/joshyorko/room-of-requirement/commit/cab092c71f03e269315dcd1e4d025710032d8609))

## [1.2.2](https://github.com/joshyorko/room-of-requirement/compare/v1.2.1...v1.2.2) (2026-01-03)


### 🐛 Bug Fixes

* Update RCC version to v18.13.0 in maintenance workflow ([dfafdaa](https://github.com/joshyorko/room-of-requirement/commit/dfafdaa5bb5f9158827fce9052659ccd30b0fead))

## [1.2.1](https://github.com/joshyorko/room-of-requirement/compare/v1.2.0...v1.2.1) (2026-01-03)


### 🐛 Bug Fixes

* Skip VS Code gcompat installation on Wolfi OS ([#96](https://github.com/joshyorko/room-of-requirement/issues/96)) ([f559507](https://github.com/joshyorko/room-of-requirement/commit/f55950706dec65e542e69fb2ae345d397acb822c))

## [1.2.0](https://github.com/joshyorko/room-of-requirement/compare/v1.1.2...v1.2.0) (2026-01-02)


### ✨ Features

* add bash configuration and enhance starship prompt for cloud integration ([bdb7d60](https://github.com/joshyorko/room-of-requirement/commit/bdb7d6016f33ff27e38e72038d6e971edc697bd5))


### 🐛 Bug Fixes

* update Dockerfile dependencies for Playwright and enhance justfile output ([981f4e5](https://github.com/joshyorko/room-of-requirement/commit/981f4e5c4c08b3a7ea0dc5a4ee944a7cc6483600))


### ♻️ Refactoring

* update devcontainer feature description and remove unused options ([01f9893](https://github.com/joshyorko/room-of-requirement/commit/01f989363b3d510e8475580e0515ae4780fb22b3))

## [1.1.2](https://github.com/joshyorko/room-of-requirement/compare/v1.1.1...v1.1.2) (2026-01-02)


### ♻️ Refactoring

* update CI workflows to improve DevContainer image build triggers and remove cicd.yaml ([d9dfb3a](https://github.com/joshyorko/room-of-requirement/commit/d9dfb3a0650e1f56c889b13288f2c2a281a2e8d4))

## [1.1.1](https://github.com/joshyorko/room-of-requirement/compare/v1.1.0...v1.1.1) (2026-01-02)


### ♻️ Refactoring

* remove direct push trigger from build-image workflow to prevent duplicate builds ([d5fed99](https://github.com/joshyorko/room-of-requirement/commit/d5fed999f66d9ae7c2e3a5fcd50bcf202352411e))
* update build-image workflow to trigger on specific paths to prevent duplicate builds ([7e1c8a4](https://github.com/joshyorko/room-of-requirement/commit/7e1c8a4c23f3d1700f4a304a8cff589cf7276636))

## [1.1.0](https://github.com/joshyorko/room-of-requirement/compare/v1.0.1...v1.1.0) (2026-01-02)


### ✨ Features

* Add Brewfiles for CLI tools, cloud tools, data tools, development tools, Kubernetes tools, and security tools ([0411e07](https://github.com/joshyorko/room-of-requirement/commit/0411e073f71ff6257ffcc71df115e50c92f49273))
* add k3d to Brewfile and update first-run notice with new environment details ([7ed370a](https://github.com/joshyorko/room-of-requirement/commit/7ed370a8e5af64bff1ea703c1a8d0db283252b7d))
* Disable VS Code shell integration to resolve conflicts with Starship prompt ([e63639f](https://github.com/joshyorko/room-of-requirement/commit/e63639f87e88b8cbea1990c7489b7bcf17e5aa85))
* enhance DevContainer setup with zsh plugins and improved Brewfile handling ([73c3197](https://github.com/joshyorko/room-of-requirement/commit/73c3197425fe718e2ec763ae97a04b23dec21818))
* Enhance Dockerfile and justfile for improved Playwright support and Brewfile management ([7ad1b04](https://github.com/joshyorko/room-of-requirement/commit/7ad1b0438a596be82d8718d9a9799462738d632e))
* Re-add bbrew to Brewfile (gcc now available for source builds) ([ed1b454](https://github.com/joshyorko/room-of-requirement/commit/ed1b4541f0e299ca30716f1a585b2d6a62a4fd66))
* Replace oh-my-zsh with zinit for modern zsh plugin management ([6aa92cb](https://github.com/joshyorko/room-of-requirement/commit/6aa92cb138be25a7f0862ef269efd14fe76f59f5))
* Update Dockerfile to refine Playwright dependencies for Wolfi compatibility ([72aa796](https://github.com/joshyorko/room-of-requirement/commit/72aa796eff99e2c5c165e98cd6b5591110071007))
* Update Homebrew installation and configuration for improved usability ([2af944b](https://github.com/joshyorko/room-of-requirement/commit/2af944b635b3747e64491c4eb1939b10bfef03b8))
* Update zsh history configuration and add directory-based history management ([46f9a65](https://github.com/joshyorko/room-of-requirement/commit/46f9a65d37e9c8a36dc139c4bf130bd66dbb8743))


### 🐛 Bug Fixes

* add explicit openssl package for CLI binary ([eb7274d](https://github.com/joshyorko/room-of-requirement/commit/eb7274d563b4fd932895297ea09b8baf1f4520bf))
* Docker permissions, Brewfile errors, and enable source builds ([c4ce609](https://github.com/joshyorko/room-of-requirement/commit/c4ce609400a841e76e4fe5a5d74f7602d0606baf))
* enhance Docker-in-Docker installation script with additional packages and improved cgroup v2 handling ([b8342f5](https://github.com/joshyorko/room-of-requirement/commit/b8342f538893a13fec1d78fa6a9ca8a0fc3f7d07))
* remove redundant version checks for git and mount in Dockerfile ([17f4b1c](https://github.com/joshyorko/room-of-requirement/commit/17f4b1ccbf4ccef7f1b015a9e88530bdca1eedff))
* remove unsupported config input from anchore/scan-action ([f9d0fdf](https://github.com/joshyorko/room-of-requirement/commit/f9d0fdf1bc127fc7d5cf2a2873e6745134cc5fab))
* streamline Dockerfile and post-create script by removing redundant flags and improving error handling ([95d0ff3](https://github.com/joshyorko/room-of-requirement/commit/95d0ff36311efa515d12aa19eccca9f49acd2628))
* use literal image name in SLSA workflow call ([9b33074](https://github.com/joshyorko/room-of-requirement/commit/9b330741ddbca9845ce4d477312b20792d6e42a4))

## [1.0.1](https://github.com/joshyorko/room-of-requirement/compare/v1.0.0...v1.0.1) (2026-01-02)


### 🐛 Bug Fixes

* add ENTRYPOINT for docker-init.sh and install Oh My Zsh ([289ce98](https://github.com/joshyorko/room-of-requirement/commit/289ce98cffe7250d0032b4ca452cf199d5c27051))
* update Dockerfile entrypoint and devcontainer configuration for improved Docker-in-Docker support ([bb045ff](https://github.com/joshyorko/room-of-requirement/commit/bb045ff1135429274fbd0ab80e10b076354946b4))

## 1.0.0 (2026-01-02)


### ✨ Features

* add AWS CLI installation to Dockerfile and update allowlists ([ec79797](https://github.com/joshyorko/room-of-requirement/commit/ec79797648380ff3670b33a8f9d399ca968a67a3))
* add container-use version and SHA256 to Dockerfile and downloads.json ([1d834ed](https://github.com/joshyorko/room-of-requirement/commit/1d834edfb2491f59df0186b33e8162a488a51006))
* add Dagger version and SHA256 to Dockerfile and downloads.json ([2ff0808](https://github.com/joshyorko/room-of-requirement/commit/2ff08089a4769c464f4e1c7a1310033aebf6f2cb))
* add hauler installation to Dockerfile and update downloads.json allowlist ([ea95c0e](https://github.com/joshyorko/room-of-requirement/commit/ea95c0e072b69981122b5d9288b9be87bc46b07c))
* add npm support for fetching package versions ([c6d9823](https://github.com/joshyorko/room-of-requirement/commit/c6d98235148c2d30593f15410213cc32f06883b7))
* **maintenance-robot:** add PyPI support for downloads updater ([a9af859](https://github.com/joshyorko/room-of-requirement/commit/a9af859ddfc28d4292fdc5a2aa17b7bae279c5c1))


### 🐛 Bug Fixes

* add --silent flag to RCC run command in maintenance workflow ([bb784f3](https://github.com/joshyorko/room-of-requirement/commit/bb784f3ff982463e743090376598fc0c69f0c0c5))
* add GITHUB_TOKEN environment variable for maintenance robot execution ([b7cd85b](https://github.com/joshyorko/room-of-requirement/commit/b7cd85bc1826631b773103d15b060dd7ac8f3e16))
* Add security-events permission for SARIF upload ([9843a0c](https://github.com/joshyorko/room-of-requirement/commit/9843a0c730c66f3f95bd7880f73523fe9088ccce))
* Add workflow_call triggers for reusable workflows ([b654c0d](https://github.com/joshyorko/room-of-requirement/commit/b654c0d1944d6bd79e358bceb7b9aecd75caab97))
* Bake post-create.sh into image for pre-built image usage ([830f21e](https://github.com/joshyorko/room-of-requirement/commit/830f21e2250898647186128fa633d231ce628422))
* Bump nushell and zoxide versions to 1.0.1 ([39f19f9](https://github.com/joshyorko/room-of-requirement/commit/39f19f997cf2c30a1ab502130c0650e35edb5ad2))
* Capture digest from docker push output and update CodeQL to v4 ([e3c3132](https://github.com/joshyorko/room-of-requirement/commit/e3c3132cee0c675781c3b99e97b695e8bb5e270b))
* **ci:** use only tag names for imageTag in devcontainers/ci step ([7ebf09e](https://github.com/joshyorko/room-of-requirement/commit/7ebf09edc16807d1e3da09c2f76633931ceae021))
* enhance Dockerfile and CI workflow for security and validation improvements ([c74b00b](https://github.com/joshyorko/room-of-requirement/commit/c74b00ba44e0ee099699721ee228b57f339377c3))
* Make postCreateCommand tolerate missing script for pre-built images ([b10dc6f](https://github.com/joshyorko/room-of-requirement/commit/b10dc6f5912c4eb481af4ae454ffa24a95624d39))
* Publish image to ghcr.io/OWNER/ror instead of ghcr.io/OWNER/REPO/ror ([785e987](https://github.com/joshyorko/room-of-requirement/commit/785e987509d7f38668fbde586c2b937cbc820389))
* remove .gitconfig bind mount - causes directory issue on Kubernetes ([2bf9c0b](https://github.com/joshyorko/room-of-requirement/commit/2bf9c0b0ba13c9594be0f27677e9503a14bc6b32))
* Remove comments from devcontainer.json ([86d1aa4](https://github.com/joshyorko/room-of-requirement/commit/86d1aa41b7b04cd89a9768625c915f3fee2d970e))
* Remove redundant multiline tags output from build step ([293149b](https://github.com/joshyorko/room-of-requirement/commit/293149b049b388c23ceacf2461c42d2f92d3fa03))
* remove redundant postStartCommand - feature entrypoint handles docker init ([b851924](https://github.com/joshyorko/room-of-requirement/commit/b851924b3c4517e0b8dfc6626ab5904f2d0d40e8))
* set CodeQL language to yaml instead of auto ([8be586b](https://github.com/joshyorko/room-of-requirement/commit/8be586b6459742da3f7ea5398bd104485585810b))
* Simplify release.yml to avoid permission issues ([58e2f07](https://github.com/joshyorko/room-of-requirement/commit/58e2f07f137598fa6fc795d6612b9454de727eef))
* Update lockfile to nushell/zoxide v1.0.1 ([a4f8b0b](https://github.com/joshyorko/room-of-requirement/commit/a4f8b0bd27180177ad4542e681ddd25b886981f7))
* update maintainer email in Dockerfile for accuracy ([5f5a607](https://github.com/joshyorko/room-of-requirement/commit/5f5a607db0cce1baede7177f4e3864bec559c87b))
* update Python and Node.js versions in conda.yaml ([9d70282](https://github.com/joshyorko/room-of-requirement/commit/9d70282c7c4e1bf8ec466216b71b5c9c31d30aba))
* update RCC version to v18.12.1 in maintenance workflow ([2351be2](https://github.com/joshyorko/room-of-requirement/commit/2351be2849184f1bd2decec093866d3bcdb18fc8))
* Use compact JSON output for GITHUB_OUTPUT ([ed50981](https://github.com/joshyorko/room-of-requirement/commit/ed50981be030c002c30fb4042dbabfbac534fcdb))
* Use direct download for nushell instead of homebrew ([2008a93](https://github.com/joshyorko/room-of-requirement/commit/2008a936f522d4007921ab6db7acb712eb168c12))
* Use direct download for zoxide instead of homebrew ([fbfc63a](https://github.com/joshyorko/room-of-requirement/commit/fbfc63ae08b8a4f9c0a2b10dcfb5795dbacc66f9))


### 📚 Documentation

* add CLAUDE.md for project guidance and maintenance instructions ([757f818](https://github.com/joshyorko/room-of-requirement/commit/757f818fc6e48fe3593d78dd30eedc727d279ecf))
* Add container-use to user-facing documentation ([b2077ee](https://github.com/joshyorko/room-of-requirement/commit/b2077ee93053189340a11b3fb0702addcf51c51a))
* add repository guidelines for project structure, commands, and best practices ([0283a51](https://github.com/joshyorko/room-of-requirement/commit/0283a516435c9997fe957b7db216f43c73089e13))
