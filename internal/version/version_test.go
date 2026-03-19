package version_test

import (
	"testing"

	"github.com/grggls/go-scaffold/internal/version"
	"github.com/stretchr/testify/assert"
)

func TestVersionDefault(t *testing.T) {
	// The default value is "dev" when not set via ldflags.
	assert.NotEmpty(t, version.Version)
}
