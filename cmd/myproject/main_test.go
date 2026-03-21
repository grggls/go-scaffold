package main

import (
	"testing"

	"github.com/stretchr/testify/require"
)

func TestRunDefaults(t *testing.T) {
	t.Setenv("MYPROJECT_LOG_LEVEL", "")
	t.Setenv("MYPROJECT_PORT", "")

	err := run()
	require.NoError(t, err)
}

func TestRunDebugLogLevel(t *testing.T) {
	t.Setenv("MYPROJECT_LOG_LEVEL", "debug")
	t.Setenv("MYPROJECT_PORT", "")

	err := run()
	require.NoError(t, err)
}

func TestRunInvalidConfig(t *testing.T) {
	t.Setenv("MYPROJECT_LOG_LEVEL", "invalid")

	err := run()
	require.Error(t, err)
}
