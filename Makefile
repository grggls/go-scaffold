.PHONY: help build test lint fmt vet check audit dev clean new bootstrap

BINARY     := myproject
MODULE     := github.com/grggls/go-scaffold
VERSION    ?= $(shell git describe --tags --always --dirty 2>/dev/null || echo "dev")
LDFLAGS    := -ldflags "-X $(MODULE)/internal/version.Version=$(VERSION)"
GO         := go
GOFLAGS    :=

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-18s\033[0m %s\n", $$1, $$2}'

build: ## Build the binary to ./bin/$(BINARY)
	$(GO) build $(LDFLAGS) -o bin/$(BINARY) ./cmd/$(BINARY)

test: ## Run tests with the race detector
	$(GO) test -race ./...

test-cov: ## Run tests with coverage report
	$(GO) test -race -coverprofile=coverage.out ./...
	$(GO) tool cover -html=coverage.out -o coverage.html
	@echo "Coverage report: coverage.html"

lint: ## Run golangci-lint
	golangci-lint run ./...

fmt: ## Format code with gofmt and goimports
	gofmt -w -s .
	goimports -w .

vet: ## Run go vet
	$(GO) vet ./...

audit: ## Check for known vulnerabilities with govulncheck
	govulncheck ./...

check: ## Run all quality gates (vet, lint, test)
	$(GO) vet ./...
	golangci-lint run ./...
	$(GO) test -race ./...

dev: ## Set up full development environment
	$(GO) install golang.org/x/tools/cmd/goimports@v0.43.0
	$(GO) install github.com/golangci/golangci-lint/v2/cmd/golangci-lint@v2.1.6
	$(GO) install golang.org/x/vuln/cmd/govulncheck@v1.1.4
	pre-commit install

clean: ## Remove build artifacts
	rm -rf bin/ coverage.out coverage.html dist/

new: ## Create a new project from this scaffold: make new PROJECT=my-project GITHUB_USER=username
ifndef PROJECT
	$(error PROJECT is required: make new PROJECT=my-project GITHUB_USER=username)
endif
ifndef GITHUB_USER
	$(error GITHUB_USER is required: make new PROJECT=my-project GITHUB_USER=username)
endif
	@echo "Creating new project: $(PROJECT)"
	gh repo create $(GITHUB_USER)/$(PROJECT) --public --clone --template grggls/go-scaffold
	cd ../$(PROJECT) && python3 scripts/bootstrap.py $(PROJECT) $(GITHUB_USER)
	cd ../$(PROJECT) && $(MAKE) dev

bootstrap: ## Rename this scaffold to your project: make bootstrap PROJECT=my-project GITHUB_USER=username
ifndef PROJECT
	$(error PROJECT is required: make bootstrap PROJECT=my-project GITHUB_USER=username)
endif
ifndef GITHUB_USER
	$(error GITHUB_USER is required: make bootstrap PROJECT=my-project GITHUB_USER=username)
endif
	python3 scripts/bootstrap.py $(PROJECT) $(GITHUB_USER)
