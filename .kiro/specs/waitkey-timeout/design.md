# WaitKey Design Document

## Overview

WaitKey is a Windows console application that implements a keyboard monitoring system with configurable timeout functionality. The application uses a polling-based approach to detect ASCII printable character input while maintaining CPU efficiency through controlled sleep intervals. The system provides real-time countdown feedback and exits with specific codes based on user input or timeout conditions.

## Architecture

The application follows a single-threaded, event-loop architecture:

```
Command Line Input → Argument Validation → Timeout Loop → Exit Handler
                                              ↓
                    Keyboard Polling ← Sleep Interval ← Time Check
                           ↓
                    Key Classification → Exit Code Determination
```

The main execution flow consists of:
1. Command line argument parsing and validation
2. Initialization of timing and display systems
3. Main monitoring loop with keyboard polling and countdown updates
4. Exit code determination based on input type or timeout

## Components and Interfaces

### ArgumentParser
- **Purpose**: Validates and parses command line arguments
- **Interface**: `parse_timeout_argument(args: List[str]) -> int`
- **Responsibilities**: 
  - Validate argument count and format
  - Convert string to positive integer
  - Handle error cases with appropriate messaging

### KeyboardMonitor
- **Purpose**: Detects and classifies keyboard input using msvcrt
- **Interface**: 
  - `check_keypress() -> Optional[int]`
  - `is_ascii_printable(byte_value: int) -> bool`
  - `handle_extended_key() -> None`
- **Responsibilities**:
  - Poll for keyboard input using msvcrt.kbhit()
  - Read characters using msvcrt.getch()
  - Classify keys as ASCII printable, extended, or non-printable
  - Handle multi-byte extended key sequences

### TimeoutManager
- **Purpose**: Manages timing and countdown display
- **Interface**:
  - `start_timer(timeout_seconds: int) -> None`
  - `get_remaining_time() -> float`
  - `update_display(remaining: int) -> None`
  - `is_expired() -> bool`
- **Responsibilities**:
  - Track elapsed time using time.monotonic()
  - Update countdown display every second
  - Determine timeout expiration

### ExitHandler
- **Purpose**: Manages program termination with appropriate exit codes
- **Interface**: `exit_with_code(code: int) -> None`
- **Responsibilities**:
  - Set exit codes based on input type or timeout
  - Handle KeyboardInterrupt for Ctrl+C

## Data Models

### TimeoutConfig
```python
@dataclass
class TimeoutConfig:
    timeout_seconds: int
    polling_interval: float = 0.03  # 30ms default
    display_update_interval: float = 1.0  # 1 second
```

### KeypressResult
```python
@dataclass
class KeypressResult:
    detected: bool
    ascii_code: Optional[int] = None
    is_extended: bool = False
    is_printable: bool = False
```

### TimingState
```python
@dataclass
class TimingState:
    start_time: float
    timeout_seconds: int
    last_display_update: float
    
    def elapsed_time(self) -> float:
        return time.monotonic() - self.start_time
    
    def remaining_time(self) -> float:
        return max(0, self.timeout_seconds - self.elapsed_time())
```
## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property Reflection

After analyzing all acceptance criteria, several properties can be consolidated:
- Properties 1.3 and 1.4 (non-integer and negative arguments) can be combined into a single "invalid argument" property
- Properties 3.2 and 3.3 (non-printable and extended keys) both test key filtering and can be combined
- Implementation detail requirements (6.1-6.3) are not functionally testable properties

### Core Properties

**Property 1: Valid timeout argument acceptance**
*For any* positive integer provided as command line argument, the system should use that exact value as the timeout period
**Validates: Requirements 1.1**

**Property 2: Invalid argument rejection**
*For any* invalid command line argument (non-integer, negative, or zero), the system should exit with code 2 and display usage message
**Validates: Requirements 1.3, 1.4**

**Property 3: ASCII key exit codes**
*For any* ASCII printable character (byte values 32-126), pressing that key should cause immediate exit with the character's decimal ASCII value as exit code
**Validates: Requirements 3.1**

**Property 4: Non-ASCII key filtering**
*For any* non-printable or extended key input, the system should ignore the keypress and continue waiting without exiting
**Validates: Requirements 3.2, 3.3**

**Property 5: Extended key sequence consumption**
*For any* extended key sequence starting with b'\x00' or b'\xe0', the system should consume the complete multi-byte sequence before continuing to monitor
**Validates: Requirements 3.4**

## Error Handling

### Input Validation Errors
- **Invalid Arguments**: Print concise usage message and exit with code 2
- **Missing Arguments**: Print concise usage message and exit with code 2

### Runtime Errors
- **KeyboardInterrupt**: Allow default exception handling, exit with code 130
- **System Errors**: Propagate msvcrt exceptions to caller for debugging

### Key Detection Errors
- **Extended Key Sequences**: Consume additional bytes to prevent state corruption
- **Non-printable Characters**: Ignore and continue monitoring without error

## Testing Strategy

### Unit Testing Approach
The testing strategy employs both unit tests and property-based tests to ensure comprehensive coverage:

- **Unit tests** verify specific examples, edge cases, and error conditions
- **Property tests** verify universal properties that should hold across all inputs
- Together they provide comprehensive coverage: unit tests catch concrete bugs, property tests verify general correctness

**Unit Testing Focus Areas:**
- Specific boundary cases (zero timeout, empty arguments)
- Error message formatting and exit code verification
- KeyboardInterrupt handling with code 130
- Initial display state verification
- Timeout expiration behavior

**Property-Based Testing Requirements:**
- Use Python's `hypothesis` library for property-based testing
- Configure each property test to run minimum 100 iterations for thorough validation
- Tag each property test with format: `**Feature: waitkey-timeout, Property {number}: {property_text}**`
- Each correctness property must be implemented by a single property-based test

**Property Testing Focus Areas:**
- Argument validation across wide range of inputs
- ASCII character handling for all printable characters (32-126)
- Non-printable key filtering across all invalid key codes
- Extended key sequence handling for various multi-byte patterns

**Test Implementation Guidelines:**
- Explore existing codebase for current test patterns
- Write minimal test solutions avoiding over-testing edge cases
- Limit verification attempts to 2 tries maximum
- Generate smart test data that constrains to valid input spaces
- Use real functionality without mocks for authentic validation

### Integration Testing
- End-to-end timeout scenarios with simulated user input
- Command line argument processing with various input combinations
- Keyboard input simulation using test harnesses

### Performance Considerations
- Verify polling intervals stay within 20-50ms range
- Monitor CPU usage during extended waiting periods
- Validate monotonic time measurement accuracy