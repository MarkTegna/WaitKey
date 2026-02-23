#!/usr/bin/env python3
# pylint: disable=invalid-name
"""
WaitKey - Windows console application that waits for keyboard input with timeout.

Monitors for ASCII printable character keypresses while displaying a countdown timer,
exiting with specific codes based on user input or timeout conditions.

Author: Mark Oldham
Created: December 30, 2025
Version: 1.0
License: MIT
"""

# Version and build information
__version__ = "1.2"
__build_date__ = "February 23, 2026"
__author__ = "Mark Oldham"

# Standard library imports (Requirements 6.1, 6.2, 6.3)
import sys      # Command line argument processing (Requirement 6.3)
import time     # Monotonic time measurement (Requirement 6.2)
import msvcrt   # Windows keyboard input detection (Requirement 6.1)
from dataclasses import dataclass
from enum import IntEnum
from typing import List, Optional


class ExitCode(IntEnum):
    """Exit codes for different termination conditions."""
    TIMEOUT_EXPIRED = 0      # Normal timeout expiration
    INVALID_ARGUMENTS = 2    # Invalid command line arguments
    CTRL_C_INTERRUPT = 130   # Ctrl+C KeyboardInterrupt
    # ASCII codes 32-126 are used for printable character exits


class ExitHandler:
    """Manages program termination with appropriate exit codes."""

    @staticmethod
    def exit_with_code(code: int, message: str = "") -> None:
        """
        Exit the program with specified code and optional message.
        
        Args:
            code: Exit code to use
            message: Optional message to print before exit
        """
        if message:
            print(message)
        sys.exit(code)

    @staticmethod
    def exit_timeout_expired() -> None:
        """Exit due to timeout expiration."""
        ExitHandler.exit_with_code(ExitCode.TIMEOUT_EXPIRED, "\nTimeout expired.")

    @staticmethod
    def exit_invalid_arguments() -> None:
        """Exit due to invalid command line arguments."""
        print_usage()
        ExitHandler.exit_with_code(ExitCode.INVALID_ARGUMENTS)

    @staticmethod
    def exit_ascii_key(ascii_code: int, char: str) -> None:
        """Exit due to ASCII printable key press."""
        message = f"\nKey pressed: '{char}' (ASCII {ascii_code})"
        ExitHandler.exit_with_code(ascii_code, message)

    @staticmethod
    def exit_ctrl_c() -> None:
        """Exit due to Ctrl+C interrupt."""
        ExitHandler.exit_with_code(ExitCode.CTRL_C_INTERRUPT)


@dataclass
class TimeoutConfig:
    """Configuration for timeout behavior."""
    timeout_seconds: int
    polling_interval: float = 0.03  # 30ms default
    display_update_interval: float = 1.0  # 1 second


@dataclass
class KeypressResult:
    """Result of keyboard input detection."""
    detected: bool
    ascii_code: Optional[int] = None
    is_extended: bool = False
    is_printable: bool = False


@dataclass
class TimingState:
    """State tracking for timing and countdown display."""
    start_time: float
    timeout_seconds: int
    last_display_update: float

    def elapsed_time(self) -> float:
        """Calculate elapsed time since start."""
        return time.monotonic() - self.start_time

    def remaining_time(self) -> float:
        """Calculate remaining time until timeout."""
        return max(0, self.timeout_seconds - self.elapsed_time())

    def is_expired(self) -> bool:
        """Check if timeout period has expired."""
        return self.elapsed_time() >= self.timeout_seconds


def print_usage():
    """Print usage message for invalid arguments."""
    print("Usage: WaitKey <timeout_seconds>")
    print("  timeout_seconds: Positive integer specifying wait time in seconds")
    print()
    print("Exit Codes:")
    print("  0   - Timeout expired (no valid key pressed)")
    print("  2   - Invalid command line arguments")
    print("  130 - Ctrl+C interrupt")
    print("  32-126 - ASCII code of pressed printable character")
    print()
    print("Batch File Example:")
    print("  WaitKey.exe 10")
    print("  if %ERRORLEVEL%==0 echo Timeout expired")
    print("  if %ERRORLEVEL%==130 echo User pressed Ctrl+C")
    print("  if %ERRORLEVEL%==32 echo User pressed Space")
    print()
    print(f"Author: {__author__}")
    print(f"Version: {__version__}")
    print(f"Build Date: {__build_date__}")


def is_ascii_printable(byte_value: int) -> bool:
    """
    Check if a byte value represents an ASCII printable character.
    
    Args:
        byte_value: The byte value to check
        
    Returns:
        bool: True if byte value is ASCII printable (32-126)
    """
    return 32 <= byte_value <= 126


def handle_extended_key() -> None:
    """
    Handle extended key sequences by consuming additional bytes.

    Extended keys (arrows, function keys, etc.) start with b'\x00' or b'\xe0'
    and are followed by additional bytes that need to be consumed to prevent
    state corruption in the input buffer.

    Uses msvcrt.kbhit() and msvcrt.getch() to safely consume the sequence.
    """
    # Extended keys have a second byte that needs to be consumed (Requirement 3.4)
    # Check if the second byte is available before attempting to read it
    if msvcrt.kbhit():
        msvcrt.getch()  # Consume the second byte to complete the sequence


def check_keypress() -> KeypressResult:
    """
    Check for keyboard input and classify the key type.

    Uses msvcrt.kbhit() to detect available input and msvcrt.getch() to read
    the key bytes. Handles extended key sequences and ASCII classification.

    Returns:
        KeypressResult: Information about detected keypress

    Exits:
        - Exit code with ASCII value if printable character pressed
    """
    # Check if any key is available without blocking (Requirement 6.1)
    if not msvcrt.kbhit():
        return KeypressResult(detected=False)

    # Read the first byte of the keypress using msvcrt.getch() (Requirement 6.1)
    key_byte = msvcrt.getch()
    byte_value = ord(key_byte)

    # Extended key detection: Check for special key prefixes (Requirement 3.4)
    # Extended keys start with 0x00 (null) or 0xE0 (extended) prefix bytes
    if byte_value in (0, 224):  # b'\x00' or b'\xe0'
        handle_extended_key()  # Consume the complete sequence
        return KeypressResult(detected=True, is_extended=True)

    # ASCII printable character detection (32-126 range) (Requirement 3.1)
    if is_ascii_printable(byte_value):
        # Immediately exit with ASCII code for valid printable characters
        ExitHandler.exit_ascii_key(byte_value, chr(byte_value))

    # Non-printable character - ignore and continue monitoring (Requirement 3.2)
    return KeypressResult(detected=True, is_printable=False)


def update_countdown_display(timing_state: TimingState) -> None:
    """
    Update countdown display if enough time has elapsed.

    Args:
        timing_state: Current timing state
    """
    current_time = time.monotonic()
    remaining = int(timing_state.remaining_time())

    # Update display every second (Requirement 2.2)
    if current_time - timing_state.last_display_update >= 1.0:
        print(f"\rWaiting... {remaining} seconds remaining", end="", flush=True)
        timing_state.last_display_update = current_time


def start_timeout_monitoring(config: TimeoutConfig) -> None:
    """
    Start the timeout monitoring with countdown display and keyboard input detection.

    Implements the main monitoring loop using time.monotonic() for accurate timing
    and controlled polling intervals for CPU efficiency.

    Args:
        config: Timeout configuration

    Exits:
        - Exit code 0 when timeout expires (Requirement 2.3)
        - Exit code with ASCII value when printable key pressed (Requirement 3.1)
    """
    # Initialize timing state using monotonic time for accuracy (Requirement 5.3)
    start_time = time.monotonic()
    timing_state = TimingState(
        start_time=start_time,
        timeout_seconds=config.timeout_seconds,
        last_display_update=start_time
    )

    # Display initial countdown showing remaining time (Requirement 2.1)
    remaining = int(timing_state.remaining_time())
    print(f"Waiting... {remaining} seconds remaining", end="", flush=True)

    # Main monitoring loop with CPU efficiency (Requirements 5.1, 5.2)
    while not timing_state.is_expired():
        # Poll for keyboard input - integrates key detection with countdown
        check_keypress()

        # Update countdown display every second (Requirement 2.2)
        update_countdown_display(timing_state)

        # Sleep for polling interval to maintain CPU efficiency (Requirement 5.2)
        # 30ms polling interval is within required 20-50ms range (Requirement 5.1)
        time.sleep(config.polling_interval)

    # Timeout period has expired - exit with code 0 (Requirement 2.3)
    ExitHandler.exit_timeout_expired()


def parse_timeout_argument(args: List[str]) -> int:
    """
    Parse and validate command line arguments for timeout value.

    Uses sys module for command line argument processing (Requirement 6.3).
    Validates that exactly one positive integer argument is provided.

    Args:
        args: Command line arguments (excluding script name)

    Returns:
        int: Valid timeout value in seconds

    Exits:
        - Exit code 2 if no arguments provided (Requirement 1.2)
        - Exit code 2 if non-integer argument provided (Requirement 1.3)
        - Exit code 2 if negative or zero argument provided (Requirements 1.4, 1.5)
    """
    # Validate argument count - exactly one argument required (Requirement 1.2)
    if len(args) == 0:
        ExitHandler.exit_invalid_arguments()

    # Check if more than one argument provided - only one timeout value allowed
    if len(args) > 1:
        ExitHandler.exit_invalid_arguments()

    timeout_str = args[0]

    try:
        # Attempt integer conversion - validates numeric format (Requirement 1.3)
        timeout_value = int(timeout_str)
    except ValueError:
        # Non-integer argument provided - exit with usage message
        ExitHandler.exit_invalid_arguments()

    # Validate positive value - zero and negative values are invalid (Requirements 1.4, 1.5)
    if timeout_value <= 0:
        ExitHandler.exit_invalid_arguments()

    # Return valid positive integer timeout value (Requirement 1.1)
    return timeout_value


def main():
    """
    Main entry point for WaitKey application.

    Coordinates all standard library module usage:
    - sys: Command line argument processing (Requirement 6.3)
    - time: Monotonic time measurement for accuracy (Requirement 6.2)
    - msvcrt: Windows keyboard input detection (Requirement 6.1)

    Handles KeyboardInterrupt (Ctrl+C) gracefully with exit code 130.
    """
    try:
        # Parse command line arguments using sys.argv (Requirement 6.3)
        timeout_seconds = parse_timeout_argument(sys.argv[1:])

        # Create configuration with validated timeout value
        config = TimeoutConfig(timeout_seconds=timeout_seconds)

        print(f"WaitKey: Waiting for keypress (timeout: {timeout_seconds} seconds)")

        # Start timeout monitoring with countdown display and keyboard detection
        start_timeout_monitoring(config)

    except KeyboardInterrupt:
        # Handle Ctrl+C interrupt gracefully (Requirement 4.1)
        ExitHandler.exit_ctrl_c()


if __name__ == "__main__":
    main()
