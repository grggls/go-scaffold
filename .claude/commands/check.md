# /check — Run Quality Gates

Run the full quality gate sequence for this Go project.

## Steps

Execute each step and report results. Stop on first failure and explain the error.

1. **Vet** — `go vet ./...`
2. **Lint** — `golangci-lint run ./...`
3. **Format** — `gofmt -l .` (fail if any files printed)
4. **Test** — `go test -race ./...`

## Expected Output

All four steps pass with no errors. If any step fails:
- Show the exact error output
- Identify the file and line number
- Suggest a fix

## Shortcut

`make check` runs all four steps in sequence.
