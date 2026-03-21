# /bootstrap — Initialize This Scaffold as a New Project

Help the user rename this scaffold to their project.

## Gather Information

Ask the user for:
1. **Project name** — kebab-case or snake_case (e.g. `url-shortener`, `my_tool`)
   - Must start with a lowercase letter
   - Only lowercase letters, digits, hyphens, or underscores
   - Cannot be `myproject` or `go-scaffold`
2. **GitHub username** — used to construct the module path (`github.com/<user>/<project>`)

## Run Bootstrap

Once you have both values, run:

```sh
python3 scripts/bootstrap.py <project-name> <github-user>
```

## What Gets Renamed

| Placeholder | Replaced With | Example |
|---|---|---|
| `myproject` | slug (kebab-case) | `url-shortener` |
| `GoScaffold` | PascalCase | `UrlShortener` |
| `MYPROJECT` | UPPER_CASE | `URL_SHORTENER` |
| `github.com/grggls/go-scaffold` | full module path | `github.com/octocat/url-shortener` |
| `cmd/myproject/` | `cmd/<slug>/` | `cmd/url-shortener/` |

## After Bootstrap

1. Run `make dev` to install tools and git hooks
2. Run `make check` to verify everything passes
3. The `scripts/bootstrap.py` file will have been deleted
