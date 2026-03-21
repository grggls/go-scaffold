# go-scaffold

[![CI](https://github.com/grggls/go-scaffold/actions/workflows/ci.yml/badge.svg)](https://github.com/grggls/go-scaffold/actions/workflows/ci.yml)
[![Go Report Card](https://goreportcard.com/badge/github.com/grggls/go-scaffold)](https://goreportcard.com/report/github.com/grggls/go-scaffold)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A production-ready Go project scaffold with batteries included.

## Features

- `cmd/` + `internal/` project layout following Go community conventions
- Configuration from environment variables with validation (`internal/config`)
- Build-time version injection via `ldflags` (`internal/version`)
- golangci-lint with curated ruleset
- Property-based tests with [pgregory.net/rapid](https://pkg.go.dev/pgregory.net/rapid)
- Race detector enabled in tests
- govulncheck for dependency vulnerability scanning
- GitHub Actions CI matrix across Go 1.23 and 1.24
- Cross-compiled release binaries (linux, darwin, windows — amd64 and arm64)
- pre-commit hooks for consistent code quality
- One-command project creation (`make new`)

## Quick Start

### One-Command Setup

```sh
make new PROJECT=my-app GITHUB_USER=octocat
```

This creates a new GitHub repo from this template and runs bootstrap automatically.

### Manual Setup

```sh
git clone https://github.com/grggls/go-scaffold.git my-app
cd my-app
python3 scripts/bootstrap.py my-app octocat
make dev
```

## Usage

```sh
make dev      # install tools and git hooks
make check    # vet + lint + test (all quality gates)
make build    # compile binary to ./bin/
make audit    # vulnerability scan
```

## Project Structure

```
go-scaffold/
├── cmd/
│   └── myproject/          # Binary entry point
│       ├── main.go
│       └── main_test.go
├── internal/
│   ├── config/             # Env-based configuration
│   │   ├── config.go
│   │   └── config_test.go
│   └── version/            # Build-time version string
│       ├── version.go
│       └── version_test.go
├── scripts/
│   └── bootstrap.py        # One-time rename tool
├── .github/
│   └── workflows/
│       ├── ci.yml          # CI pipeline
│       └── release.yml     # Cross-compiled release binaries
├── .golangci.yml           # Lint configuration
├── .pre-commit-config.yaml # Git hooks
├── CLAUDE.md               # Claude Code instructions
├── CONTRIBUTING.md
└── Makefile
```

### `cmd/myproject/` — Binary Entry Point
Main package. Loads config, initialises the logger, starts the application.

### `internal/config/` — Configuration
Loads and validates configuration from environment variables. Add new settings here.

| Variable | Default | Description |
|---|---|---|
| `MYPROJECT_LOG_LEVEL` | `info` | Log verbosity: `debug`, `info`, `warn`, `error` |
| `MYPROJECT_PORT` | `8080` | TCP port |

### `internal/version/` — Version String
Set at build time:
```sh
go build -ldflags "-X github.com/grggls/go-scaffold/internal/version.Version=v1.2.3" ./cmd/myproject
```

### `scripts/bootstrap.py` — One-Time Rename Tool
Replaces all placeholder strings with your project name and GitHub username.
Deletes itself after use.

## Make Targets

| Target | Description |
|---|---|
| `make build` | Compile binary to `./bin/` |
| `make test` | Run tests with race detector |
| `make test-cov` | Tests + HTML coverage report |
| `make lint` | Run golangci-lint |
| `make fmt` | Format with gofmt + goimports |
| `make vet` | Run go vet |
| `make audit` | govulncheck vulnerability scan |
| `make check` | All quality gates |
| `make dev` | Install tools + pre-commit hooks |
| `make new` | Create new project from scaffold |
| `make bootstrap` | Rename scaffold in-place |
| `make clean` | Remove build artifacts |

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
