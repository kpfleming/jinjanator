# Changelog

All notable changes to this project will be documented in this file.

The format is based on [*Keep a
Changelog*](https://keepachangelog.com/en/1.0.0/) and this project
adheres to [*Calendar Versioning*](https://calver.org/).

The **first number** of the version is the year.

The **second number** is incremented with each release, starting at 1
for each year.

The **third number** is when we need to start branches for older
releases (only for emergencies).

Committed changes for the next release can be found in the ["changelog.d"
directory](https://github.com/kpfleming/jinjanator/tree/main/changelog.d)
in the project repository.

<!--
Do *NOT* add changelog entries here!

This changelog is managed by towncrier and is compiled at release time.

See https://github.com/kpfleming/jinjanator/blob/main/.github/CONTRIBUTING.md#changelog for details.
-->

<!-- towncrier release notes start -->

## [26.4.2](https://github.com/kpfleming/jinjanator/tree/26.4.2) - 2027-01-01

### Fixes

- Ensure that suffix and option-name parsing is done consistently.
  

## [26.4.1](https://github.com/kpfleming/jinjanator/tree/26.4.1) - 2026-12-12
No significant changes.


## [26.4.0](https://github.com/kpfleming/jinjanator/tree/26.4.0) - 2026-12-11

### Fixes

- Read the data file and write the output file (`-o`) as UTF-8, like the template, instead of in the locale encoding, which broke non-ASCII text on Windows.
  

## [26.3.0](https://github.com/kpfleming/jinjanator/tree/26.3.0) - 2026-10-27

### Changes

- Version and plugin information is now printed only when `--version` is requested,
  instead of before each template render. The `--quiet` flag remains accepted.
  [#64](https://github.com/kpfleming/jinjanator/issues/64)

## [26.2.0](https://github.com/kpfleming/jinjanator/tree/26.2.0) - 2026-10-13

### Additions

- Added support for Python 3.15.
  


### Changes

- Update to version 26.2.0 of jinjanator-plugins.
  

## [26.1.0](https://github.com/kpfleming/jinjanator/tree/26.1.0) - 2026-10-11

### Backwards-incompatible Changes

- Support for Python 3.10 has been removed. Since the minimum supported
  version is now 3.11, the code has been updated to use features
  introduced in that version.
  
- Upgrade to version 26.1.0 of jinjanator-plugins.
  

## [25.3.1](https://github.com/kpfleming/jinjanator/tree/25.3.1) - 2025-12-24

### Fixes

- Improved documentation of format options, and corrected an error in example for JSON data format.
  [#61](https://github.com/kpfleming/jinjanator/issues/61)

## [25.3.0](https://github.com/kpfleming/jinjanator/tree/25.3.0) - 2025-10-18

### Backwards-incompatible Changes

- Support for Python 3.9 has been removed, and support for Python 3.14
  has been added. Since the minimum supported version is now 3.10, the
  code has been updated to use features introduced in that version.
  
- Upgrade to version 25.1.0 of jinjanator-plugins.
  

## [25.2.0](https://github.com/kpfleming/jinjanator/tree/25.2.0) - 2025-05-01

### Fixes

- Corrected behavior of '--customize' argument when the customization file
  doesn't contain every possible type of customization function
  (contributed by @itamaro).
  [#48](https://github.com/kpfleming/jinjanator/issues/48)

## [25.1.0](https://github.com/kpfleming/jinjanator/tree/25.1.0) - 2025-02-09

### Additions

- Added support for '--filters', '--tests' and '--customize' from j2cli
  (contributed by @mlasevich).
  [#46](https://github.com/kpfleming/jinjanator/issues/46)
- Added testing against Python 3.13 (again).
  

## [24.4.0](https://github.com/kpfleming/jinjanator/tree/24.4.0) - 2024-10-13

### Backwards-incompatible Changes

- Added support for Python 3.13, and removed support for Python 3.8.
  
- Upgraded to version 24.2.0 of jinjanator-plugins.
  

## [24.3.0](https://github.com/kpfleming/jinjanator/tree/24.3.0) - 2024-08-03

### Additions

- Support for full 'interpolation' in env-format input files (contributed by @lgtml)
  [#36](https://github.com/kpfleming/jinjanator/issues/36)

## [24.2.0](https://github.com/kpfleming/jinjanator/tree/24.2.0) - 2024-06-11

### Additions

- Added 'j2' CLI entrypoint, for users converting from 'j2cli'.
  [#25](https://github.com/kpfleming/jinjanator/issues/25)
- Added support for Python 3.13.
  [#31](https://github.com/kpfleming/jinjanator/issues/31)

## [24.1.0](https://github.com/kpfleming/jinjanator/tree/24.1.0) - 2024-04-27

### Additions

- Support for 'extensions' plugins which enable Jinja2 extensions (contributed by @llange)
  [#29](https://github.com/kpfleming/jinjanator/issues/29)

## [23.7.0](https://github.com/kpfleming/jinjanator/tree/23.7.0) - 2023-10-07

### Additions

- Added Python 3.12 support.
  [#23](https://github.com/kpfleming/jinjanator/issues/23)


## [23.6.0](https://github.com/kpfleming/jinjanator/tree/23.6.0) - 2023-08-01

### Backwards-incompatible Changes

- Upgraded to plugins API 23.4.
  


### Additions

- Added support for 'sequence' data in YAML-format input.
  [#14](https://github.com/kpfleming/jinjanator/issues/14)
- Added support for 'array' data in JSON-format input.
  [#15](https://github.com/kpfleming/jinjanator/issues/15)
- Added list of discovered plugins to '--version' output.
  [#16](https://github.com/kpfleming/jinjanator/issues/16)
- Options-related errors from format parsers are now handled.
  [#17](https://github.com/kpfleming/jinjanator/issues/17)


## [23.5.0](https://github.com/kpfleming/jinjanator/tree/23.5.0) - 2023-07-24

### Additions

- Added link to Ansible plugin.
  


### Fixes

- Corrected content of LICENSE file.
  
- Corrected formatting of README on PyPI.


## [23.4.0](https://github.com/kpfleming/jinjanator/tree/23.4.0) - 2023-07-24

### Backwards-incompatible Changes

- Moved plugin API to the jinjanator-plugins package.
  [#12](https://github.com/kpfleming/jinjanator/issues/12)


## [23.3.0](https://github.com/kpfleming/jinjanator/tree/23.3.0) - 2023-07-22

### Fixes

- Disabled Jinja2 'autoescape' feature since it can produce incorrect output.
  [#8](https://github.com/kpfleming/jinjanator/issues/8)
- Add missing 'attrs' package to project dependencies.
  [#9](https://github.com/kpfleming/jinjanator/issues/9)


## [23.2.0](https://github.com/kpfleming/jinjanator/tree/23.2.0) - 2023-07-22

### Fixes

- Resolved crash when writing final output. Increased test coverage to avoid regressions.
  [#7](https://github.com/kpfleming/jinjanator/issues/7)


## [23.1.0](https://github.com/kpfleming/jinjanator/tree/23.1.0) - 2023-07-22

### Added

- Initial release!
