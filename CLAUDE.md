# myproject

## Project Overview
Go scaffold using `cmd/` + `internal/` layout, managed with Go modules, targeting Go 1.23+.

## Validation Loop
After ANY code change, run this sequence. All must pass before a task is complete:
1. `go vet ./...` — static analysis
2. `golangci-lint run ./...` — lint
3. `gofmt -l .` — format check (output must be empty)
4. `go test -race ./...` — tests with race detector

Shortcut: `make check` runs all four.

## Quick Commands
- `make check` — all quality gates
- `make test-cov` — tests with coverage report (opens coverage.html)
- `make dev` — install tools and git hooks
- `make fmt` — auto-format with gofmt + goimports
- `make build` — compile binary to ./bin/
- `make audit` — dependency vulnerability scan (govulncheck)
- `make clean` — remove generated files

## Conventions

- Go 1.23+, strict golangci-lint, gofmt/goimports for formatting
- `cmd/<binary>/` for main packages, `internal/` for private packages
- All exported symbols must have doc comments
- Errors must be wrapped with `%w` when propagated across package boundaries
- No `init()` functions (enforced by linter)
- No global mutable state
- Feature branches, conventional commits
- Line length: 100 characters (golangci-lint enforced)
- ≥80% test coverage maintained

## Testing Conventions

- Use `github.com/stretchr/testify` for assertions (`require` for fatal, `assert` for non-fatal)
- Use `t.Setenv()` for env var overrides — never `os.Setenv` directly in tests
- Use `pgregory.net/rapid` for property-based tests on functions accepting arbitrary input
- Table-driven tests for multiple input/output combinations
- `_test` package suffix for black-box testing of exported APIs

## Security Conventions
- Never hardcode secrets, API keys, or passwords — use environment variables
- Use `crypto/rand` for cryptographic randomness (not `math/rand`)
- Validate and sanitize all external input — see `internal/config` for the pattern
- Log errors but never log secrets or PII
- Run `make audit` to check dependencies for known vulnerabilities (govulncheck)

## Structure
- `cmd/myproject/` — main package (binary entry point)
- `internal/config/` — environment-based configuration loading and validation
- `internal/version/` — build-time version injection via ldflags
- `.github/workflows/` — CI (ci.yml), release (release.yml)
- `.github/ISSUE_TEMPLATE/` — bug and feature request templates
- `.github/pull_request_template.md` — PR checklist
- `scripts/` — utility scripts (bootstrap.py is one-time setup, delete after use)
- `CONTRIBUTING.md` — contribution guide
- `.claude/commands/` — Claude Code slash commands

## Dependencies
- Managed via Go modules (`go.mod`)
- Dev tools: golangci-lint, govulncheck, goimports, pre-commit
- Runtime deps: github.com/stretchr/testify (test), pgregory.net/rapid (property tests)
- Zero runtime dependencies in the application binary by default

## Version Injection
Build with version info:
```sh
go build -ldflags "-X github.com/grggls/go-scaffold/internal/version.Version=$(git describe --tags)" ./cmd/myproject
```
Or simply: `make build`
