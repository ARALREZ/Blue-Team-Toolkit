# File Integrity Checker

An educational Blue Team command-line and desktop utility that calculates the
SHA-256 hash of a file and displays it.

Version 0.1 implements the desktop (Qt 6 Widgets) application.

## Features (v0.1)

- Calculate the SHA-256 hash of a selected file.
- Read files safely in binary mode, in chunks (64 KB), without loading the
  whole file into memory.
- Display the resulting 64-character hexadecimal hash.
- Clear the interface.
- Handle common errors with clear messages and non-zero exit behavior.

## Technology Stack

- C++17
- Qt 6 Widgets (GUI)
- OpenSSL (EVP API for SHA-256)
- CMake 3.16+
- Standard C++ file handling

## Requirements

- C++17 compiler
- CMake 3.16+
- Qt 6 (Widgets module)
- OpenSSL

## Building

```bash
cmake -S . -B build
cmake --build build
```

The resulting executable is `build/fic`.

## Usage

Launch the application:

```bash
./build/fic
```

### GUI Workflow

1. Click **Browse...** and select a file.
2. Click **Calculate SHA-256**.
3. View the 64-character hexadecimal hash.
4. Click **Clear** to reset the interface.

### Error Handling

The application handles:

- No file selected.
- User cancels the file dialog.
- File does not exist.
- File cannot be opened.
- File cannot be read.
- SHA-256 initialization failure.
- SHA-256 calculation failure.

## Testing

Verify the SHA-256 implementation with known test vectors.

| Input | Expected SHA-256 |
|---|---|
| `abc` | `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` |
| Empty file | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Additional checks: normal text file, binary file, large file, nonexistent file.

## Project Structure

```text
File Integrity Checker/
|
|-- CMakeLists.txt
|-- main.cpp
|-- .gitignore
```

## Scope Limitations (v0.1)

Not implemented in this version:

- Directory scanning.
- Manifest generation.
- File modification detection.
- File monitoring.
- GUI beyond the simple desktop interface.
- Network communication.
- VirusTotal integration.

These may be considered in future versions.

## License

Educational project.
