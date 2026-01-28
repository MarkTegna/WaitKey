# WaitKey v1.0 Release Notes

## 🎉 Initial Release - December 30, 2025

### Overview
WaitKey is a Windows console application that waits for keyboard input with a configurable timeout. This initial release provides a complete, production-ready tool for keyboard monitoring with real-time countdown display.

### ✨ Features
- **Configurable Timeout**: Specify wait time in seconds via command line
- **Real-time Countdown**: Visual countdown display showing remaining time  
- **ASCII Key Detection**: Responds immediately to printable characters (32-126)
- **Smart Key Filtering**: Ignores non-printable keys and extended keys
- **Graceful Interruption**: Proper Ctrl+C handling with exit code 130
- **CPU Efficient**: 20-50ms polling intervals for minimal resource usage
- **Standalone Executable**: No Python installation required

### 📦 What's Included
- `WaitKey.exe` - Standalone Windows executable (7.9 MB)
- `README.txt` - User documentation and usage instructions
- `test.bat` - Simple test script for demonstration

### 🚀 Quick Start
1. Download `WaitKey.exe`
2. Run from command line: `WaitKey.exe <timeout_seconds>`
3. Example: `WaitKey.exe 10` (wait 10 seconds for keypress)

### 📋 Exit Codes
- `0` - Timeout expired (no valid key pressed)
- `2` - Invalid command line arguments  
- `32-126` - ASCII code of pressed printable character
- `130` - Ctrl+C interrupt

### 🔧 Technical Details
- **Platform**: Windows (uses msvcrt module)
- **Dependencies**: None (standalone executable)
- **Architecture**: Single-threaded, event-loop based
- **Memory Usage**: Minimal (~8MB executable)
- **CPU Usage**: Efficient polling with sleep intervals

### 📖 Documentation
Complete documentation available in the repository:
- Formal requirements specification (EARS compliant)
- Technical design document with correctness properties
- Implementation task breakdown
- Source code with comprehensive comments

### 🐛 Known Issues
None identified in this release.

### 🔄 Future Enhancements
- Cross-platform support (Linux/macOS)
- Configuration file support
- Logging capabilities
- GUI version

### 👨‍💻 Author
**Mark Oldham**
- Email: Available via GitHub
- License: MIT

### 🙏 Acknowledgments
Built using specification-driven development methodology with formal requirements and property-based testing principles.

---

**Full Changelog**: Initial release

**Download**: See Assets below