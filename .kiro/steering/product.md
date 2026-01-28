# Product Overview

WaitKey is a Windows console application that monitors keyboard input with configurable timeout functionality. It provides real-time countdown display and responds immediately to ASCII printable character keypresses.

## Core Purpose
- Wait for keyboard input with user-specified timeout duration
- Display countdown timer showing remaining time
- Exit with specific codes based on input type or timeout conditions
- Provide CPU-efficient monitoring with minimal system resource usage

## Key Features
- Configurable timeout via command line (positive integer seconds)
- Real-time countdown display (updates every second)
- ASCII printable character detection (space through tilde, codes 32-126)
- Smart key filtering (ignores non-printable and extended keys)
- Graceful Ctrl+C interrupt handling
- Standalone executable with no external dependencies

## Target Users
- System administrators needing timed keyboard input monitoring
- Batch script developers requiring user interaction with timeout
- Automation engineers building interactive command-line tools

## Exit Code Behavior
- `0`: Timeout expired without valid keypress
- `2`: Invalid command line arguments
- `32-126`: ASCII code of pressed printable character
- `130`: Ctrl+C interrupt

## Author & License
- Author: Mark Oldham
- Version: 1.0 (December 30, 2025)
- License: MIT