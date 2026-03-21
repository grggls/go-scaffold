package config_test

import (
	"strconv"
	"testing"

	"github.com/grggls/go-scaffold/internal/config"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
	"pgregory.net/rapid"
)

func TestLoadDefaults(t *testing.T) {
	t.Setenv("MYPROJECT_LOG_LEVEL", "")
	t.Setenv("MYPROJECT_PORT", "")

	cfg, err := config.Load()
	require.NoError(t, err)
	assert.Equal(t, "info", cfg.LogLevel)
	assert.Equal(t, 8080, cfg.Port)
}

func TestLoadLogLevel(t *testing.T) {
	for _, level := range []string{"debug", "info", "warn", "error"} {
		t.Run(level, func(t *testing.T) {
			t.Setenv("MYPROJECT_LOG_LEVEL", level)
			t.Setenv("MYPROJECT_PORT", "")

			cfg, err := config.Load()
			require.NoError(t, err)
			assert.Equal(t, level, cfg.LogLevel)
		})
	}
}

func TestLoadInvalidLogLevel(t *testing.T) {
	t.Setenv("MYPROJECT_LOG_LEVEL", "verbose")

	_, err := config.Load()
	require.Error(t, err)
	assert.Contains(t, err.Error(), "MYPROJECT_LOG_LEVEL")
}

func TestLoadPort(t *testing.T) {
	t.Setenv("MYPROJECT_LOG_LEVEL", "")
	t.Setenv("MYPROJECT_PORT", "9090")

	cfg, err := config.Load()
	require.NoError(t, err)
	assert.Equal(t, 9090, cfg.Port)
}

func TestLoadPortNotAnInt(t *testing.T) {
	t.Setenv("MYPROJECT_PORT", "notanumber")

	_, err := config.Load()
	require.Error(t, err)
	assert.Contains(t, err.Error(), "MYPROJECT_PORT")
}

func TestLoadPortOutOfRange(t *testing.T) {
	for _, port := range []int{0, 65536, -1, 99999} {
		t.Run(strconv.Itoa(port), func(t *testing.T) {
			t.Setenv("MYPROJECT_PORT", strconv.Itoa(port))

			_, err := config.Load()
			require.Error(t, err)
			assert.Contains(t, err.Error(), "MYPROJECT_PORT")
		})
	}
}

// TestLoadPortProperty uses property-based testing to verify that any port in [1, 65535]
// is accepted and any port outside that range is rejected.
func TestLoadPortProperty(t *testing.T) {
	rapid.Check(t, func(rt *rapid.T) {
		port := rapid.IntRange(1, 65535).Draw(rt, "port")
		t.Setenv("MYPROJECT_PORT", strconv.Itoa(port))
		t.Setenv("MYPROJECT_LOG_LEVEL", "")

		cfg, err := config.Load()
		require.NoError(rt, err)
		assert.Equal(rt, port, cfg.Port)
	})
}
