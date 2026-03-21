// Command myproject is the entry point for the GoScaffold application.
package main

import (
	"fmt"
	"log/slog"
	"os"

	"github.com/grggls/go-scaffold/internal/config"
	"github.com/grggls/go-scaffold/internal/version"
)

func main() {
	if err := run(); err != nil {
		fmt.Fprintf(os.Stderr, "error: %v\n", err)
		os.Exit(1)
	}
}

func run() error {
	cfg, err := config.Load()
	if err != nil {
		return fmt.Errorf("loading config: %w", err)
	}

	level := slog.LevelInfo
	if cfg.LogLevel == "debug" {
		level = slog.LevelDebug
	}

	logger := slog.New(slog.NewJSONHandler(os.Stdout, &slog.HandlerOptions{
		Level:       level,
		AddSource:   false,
		ReplaceAttr: nil,
	}))
	slog.SetDefault(logger)

	slog.Info("GoScaffold starting", "version", version.Version, "port", cfg.Port)

	return nil
}
