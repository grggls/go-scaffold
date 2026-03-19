# Contributing

## Development Setup

```sh
git clone https://github.com/grggls/go-scaffold.git
cd go-scaffold
make dev
```

`make dev` installs:
- `golangci-lint` — linter
- `govulncheck` — vulnerability scanner
- `goimports` — import formatter
- pre-commit hooks

## Workflow

1. Fork the repo and create a feature branch: `git checkout -b feature/my-change`
2. Make your changes
3. Run `make check` — all gates must pass
4. Commit with a [Conventional Commit](https://www.conventionalcommits.org/) message
5. Open a pull request

## Quality Gates

```sh
make check
```

Runs in order:
1. `go vet ./...`
2. `golangci-lint run ./...`
3. `gofmt -l .` (output must be empty)
4. `go test -race ./...`

All four must pass before a PR will be merged.

## Commit Convention

```
feat: add short description
fix: correct something
docs: update readme
chore: bump dependency
test: add coverage for edge case
refactor: simplify config loading
```

## Adding a New Configuration Variable

1. Add the field to `Config` in `internal/config/config.go`
2. Add the env var name to the `Load()` doc comment
3. Read and validate the value in `Load()`
4. Add tests in `internal/config/config_test.go` (table-driven + property-based)
5. Document the variable in `README.md`

## Release Process

Push a tag: `git tag v1.2.3 && git push origin v1.2.3`

The release workflow builds cross-compiled binaries for linux/darwin/windows and
creates a GitHub Release with checksums automatically.
