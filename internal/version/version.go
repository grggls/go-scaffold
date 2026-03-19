// Package version exposes the build-time version string injected via ldflags.
package version

// Version is set at build time via:
//
//	go build -ldflags "-X github.com/grggls/go-scaffold/internal/version.Version=v1.2.3"
//
// It defaults to "dev" when built without the flag.
var Version = "dev"
