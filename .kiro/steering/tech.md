# Technology Stack

## Language & Platform
- **Language**: Python 3.7+
- **Platform**: Windows (uses Windows-specific `msvcrt` module)
- **Architecture**: Single-threaded, event-loop based

## Dependencies
- **Standard Library Only**: No external dependencies
  - `sys`: Command line argument processing
  - `time`: Monotonic time measurement for accuracy
  - `msvcrt`: Windows keyboard input detection (kbhit, getch)

## Build System
- **Build Tool**: PyInstaller
- **Configuration**: `WaitKey.spec` (PyInstaller spec file)
- **Output**: Standalone executable (`WaitKey.exe`)

## Common Commands

### Development
```cmd
# Run from source
python WaitKey.py <timeout_seconds>

# Example usage
python WaitKey.py 10
```

### Building
```cmd
# Install PyInstaller (if not already installed)
pip install pyinstaller

# Build standalone executable
python -m PyInstaller --onefile --console --name WaitKey WaitKey.py

# Alternative using spec file
pyinstaller WaitKey.spec
```

### Testing
```cmd
# Run basic functionality test
test.bat

# Manual testing examples
WaitKey.exe 5    # Test 5-second timeout
WaitKey.exe 30   # Test 30-second timeout
```

## Code Architecture
- **Polling-based**: 20-50ms intervals for CPU efficiency
- **Monotonic timing**: Uses `time.monotonic()` for accurate time measurement
- **Dataclass models**: `TimeoutConfig`, `KeypressResult`, `TimingState`
- **Enum exit codes**: `ExitCode` IntEnum for standardized exit values
- **Modular design**: Separate handlers for arguments, keyboard, timing, and exits

## Performance Characteristics
- **Memory**: ~8MB executable size
- **CPU**: Minimal usage with controlled sleep intervals
- **Polling**: 30ms default interval (configurable 20-50ms range)
- **Display updates**: 1-second intervals for countdown