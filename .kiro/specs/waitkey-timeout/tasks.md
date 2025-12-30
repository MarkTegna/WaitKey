# Implementation Plan

- [x] 1. Set up project structure and argument parsing





  - Create WaitKey.py with main function structure
  - Implement command line argument validation and parsing
  - Add usage message display for invalid arguments
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

- [ ]* 1.1 Write property test for argument validation
  - **Property 1: Valid timeout argument acceptance**
  - **Validates: Requirements 1.1**

- [ ]* 1.2 Write property test for invalid argument rejection
  - **Property 2: Invalid argument rejection**
  - **Validates: Requirements 1.3, 1.4**

- [ ]* 1.3 Write unit tests for specific argument cases
  - Test no arguments provided (exit code 2)
  - Test zero argument (exit code 2)
  - Test usage message format
  - _Requirements: 1.2, 1.5_

- [ ] 2. Implement keyboard monitoring with msvcrt
  - Create keyboard detection functions using msvcrt.kbhit() and msvcrt.getch()
  - Implement ASCII printable character classification (32-126)
  - Add extended key sequence detection and handling
  - _Requirements: 3.1, 3.2, 3.3, 3.4, 6.1_

- [ ]* 2.1 Write property test for ASCII key handling
  - **Property 3: ASCII key exit codes**
  - **Validates: Requirements 3.1**

- [ ]* 2.2 Write property test for non-ASCII key filtering
  - **Property 4: Non-ASCII key filtering**
  - **Validates: Requirements 3.2, 3.3**

- [ ]* 2.3 Write property test for extended key sequence consumption
  - **Property 5: Extended key sequence consumption**
  - **Validates: Requirements 3.4**

- [ ]* 2.4 Write unit tests for keyboard monitoring
  - Test extended key sequence handling
  - Test non-printable character filtering
  - _Requirements: 3.2, 3.3, 3.4_

- [x] 3. Implement timing and countdown display





  - Create timing system using time.monotonic() for accurate measurement
  - Implement countdown display that updates every second
  - Add timeout detection and exit with code 0
  - _Requirements: 2.1, 2.2, 2.3, 5.3, 6.2_

- [ ]* 3.1 Write unit tests for timing system
  - Test initial display shows correct countdown
  - Test timeout expiration exits with code 0
  - Test monotonic time usage
  - _Requirements: 2.1, 2.3, 5.3_

- [x] 4. Implement main monitoring loop with CPU efficiency




  - Create polling loop with 20-50ms intervals
  - Add sleep functionality between polling cycles
  - Integrate keyboard monitoring with countdown display
  - _Requirements: 5.1, 5.2_

- [ ]* 4.1 Write integration tests for main loop
  - Test polling interval timing
  - Test CPU efficiency during waiting
  - _Requirements: 5.1, 5.2_

- [x] 5. Add Ctrl+C handling and exit code management




  - Implement KeyboardInterrupt handling for Ctrl+C
  - Ensure exit with code 130 for Ctrl+C
  - Add exit code determination based on input type
  - _Requirements: 4.1_

- [ ]* 5.1 Write unit test for Ctrl+C handling
  - Test KeyboardInterrupt results in exit code 130
  - _Requirements: 4.1_

- [x] 6. Final integration and code quality




  - Ensure PEP8 compliance and code readability
  - Add inline comments for key detection and timeout logic
  - Verify all standard library module usage (sys, time, msvcrt)
  - _Requirements: 6.1, 6.2, 6.3_

- [x] 7. Checkpoint - Ensure all tests pass




  - Ensure all tests pass, ask the user if questions arise.