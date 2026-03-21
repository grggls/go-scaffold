// Package config loads and validates application configuration from environment variables.
package config

import (
	"errors"
	"fmt"
	"os"
	"strconv"
)

// Config holds validated application configuration.
type Config struct {
	// LogLevel controls the verbosity of log output.
	// Accepted values: "debug", "info", "warn", "error". Default: "info".
	LogLevel string

	// Port is the TCP port the server listens on. Default: 8080.
	Port int
}

// Load reads configuration from environment variables and returns a validated Config.
//
// Environment variables:
//
//	MYPROJECT_LOG_LEVEL  Log verbosity (debug|info|warn|error). Default: "info".
//	MYPROJECT_PORT       TCP port. Default: 8080.
func Load() (*Config, error) {
	cfg := &Config{
		LogLevel: "info",
		Port:     8080,
	}

	if v := os.Getenv("MYPROJECT_LOG_LEVEL"); v != "" {
		if err := validateLogLevel(v); err != nil {
			return nil, fmt.Errorf("MYPROJECT_LOG_LEVEL: %w", err)
		}

		cfg.LogLevel = v
	}

	if v := os.Getenv("MYPROJECT_PORT"); v != "" {
		port, err := strconv.Atoi(v)
		if err != nil {
			return nil, fmt.Errorf("MYPROJECT_PORT: must be an integer, got %q", v)
		}

		if err := validatePort(port); err != nil {
			return nil, fmt.Errorf("MYPROJECT_PORT: %w", err)
		}

		cfg.Port = port
	}

	return cfg, nil
}

var errInvalidLogLevel = errors.New("must be one of: debug, info, warn, error")

func validateLogLevel(level string) error {
	switch level {
	case "debug", "info", "warn", "error":
		return nil
	default:
		return errInvalidLogLevel
	}
}

var errPortOutOfRange = errors.New("must be between 1 and 65535")

func validatePort(port int) error {
	if port < 1 || port > 65535 {
		return errPortOutOfRange
	}

	return nil
}
