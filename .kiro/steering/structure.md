# Project Structure

## Root Directory Layout
```
WaitKey/
├── WaitKey.py              # Main application source code
├── WaitKey.spec            # PyInstaller build configuration
├── README.md               # Project documentation
├── RELEASE_NOTES.md        # Version history and changelog
├── LICENSE                 # MIT license file
├── .gitignore              # Git ignore patterns
├── WaitKey-v1.0.exe        # Built executable (versioned)
├── WaitKey-v1.0-Windows.zip # Release package
├── .venv/                  # Python virtual environment
├── build/                  # PyInstaller build artifacts
├── dist/                   # PyInstaller output directory
├── __pycache__/            # Python bytecode cache
└── .git/                   # Git repository data
```

## Kiro Configuration
```
.kiro/
├── specs/                  # Feature specifications
│   └── waitkey-timeout/
│       ├── requirements.md # EARS-compliant requirements
│       ├── design.md       # Technical design document
│       └── tasks.md        # Implementation task breakdown
└── steering/               # AI assistant guidance
    ├── product.md          # Product overview and features
    ├── tech.md             # Technology stack and commands
    └── structure.md        # This file - project organization
```

## Release Package Structure
```
release-package/
├── WaitKey.exe             # Standalone executable
├── README.txt              # User documentation
├── LICENSE                 # MIT license
├── RELEASE_NOTES.md        # Version notes
└── test.bat                # Simple test script
```

## Code Organization Patterns

### Main Application (`WaitKey.py`)
- **Single file architecture**: All functionality in one Python file
- **Class-based components**: Separate classes for different concerns
- **Dataclass models**: Type-safe configuration and state objects
- **Enum constants**: Standardized exit codes and magic numbers

### Key Components Structure
- `ExitCode(IntEnum)`: Exit code constants
- `ExitHandler`: Program termination management
- `TimeoutConfig`: Configuration dataclass
- `KeypressResult`: Keyboard input result dataclass
- `TimingState`: Timing and countdown state dataclass
- Function-based modules: Argument parsing, keyboard monitoring, timing

### Specification-Driven Development
- **Requirements**: EARS (Easy Approach to Requirements Syntax) format
- **Design**: Formal correctness properties and architecture
- **Tasks**: Incremental implementation with property-based testing
- **Documentation**: Comprehensive inline comments and docstrings

## File Naming Conventions
- **Executables**: `WaitKey.exe`, `WaitKey-v1.0.exe` (versioned releases)
- **Archives**: `WaitKey-v1.0-Windows.zip` (platform-specific releases)
- **Documentation**: `README.md`, `RELEASE_NOTES.md` (Markdown format)
- **Configuration**: `WaitKey.spec` (tool-specific extensions)

## Development Workflow
1. **Specifications**: Define requirements, design, and tasks in `.kiro/specs/`
2. **Implementation**: Single-file Python development in `WaitKey.py`
3. **Testing**: Property-based and unit testing (as specified in tasks)
4. **Building**: PyInstaller compilation to standalone executable
5. **Packaging**: Release package creation in `release-package/`
6. **Distribution**: Versioned executables and zip archives