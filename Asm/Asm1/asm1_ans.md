
# CSCI3100 Assignment 1 - CMake Project

## Project Overview
This project demonstrates the use of CMake as a build system generator for compiling a simple C++ "Hello World" program.

## Questions and Answers

### 1. What is the purpose of the file CMakeLists.txt? (5 marks)
The CMakeLists.txt file serves as the configuration file that tells CMake how to build the project. It defines project properties, compiler settings, source files, and build targets, allowing CMake to generate appropriate build files (like Makefiles) for the specific platform and compiler being used.

### 2. What does the command cmake .. do? Please elaborate. (5 marks)
The command `cmake ..` configures the project by reading the CMakeLists.txt file from the parent directory and generating platform-specific build files in the current directory. It detects the compiler, sets up build rules, and creates a Makefile that can be used to compile the project, essentially translating the high-level CMake configuration into native build instructions.

### 3. Why is it important to specify the C++ standard in the CMakeLists.txt? (5 marks)
Specifying the C++ standard ensures consistent compilation behavior across different environments and compilers. It guarantees that the code will be compiled using the same language features and standards, preventing compatibility issues and ensuring that the program behaves identically regardless of the default compiler settings on different systems.

### 4. Explain why the CMake configuration file CMakeLists.txt can be or cannot be considered as a kind of documentation (say, regarding the project structure, build configuration, library dependencies). (5 marks)
CMakeLists.txt can be considered a form of documentation because it explicitly describes the project structure, build requirements, dependencies, and compilation settings in a structured format. However, it's primarily a configuration file rather than traditional documentation, as it serves a functional purpose in the build process while also providing information about how the project should be built.

### 5. Why are Out-of-Source builds beneficial? (5 marks)
Out-of-source builds keep the build artifacts separate from the source code, maintaining a clean project structure and allowing multiple build configurations to coexist. This approach prevents build files from cluttering the source directory, makes it easier to clean builds, and enables parallel development of different build variants without conflicts.

### 6. Before the build system CMake became available, Makefile was the standard method for configuring builds. CMake, in fact, generates the Makefile in the build directory for you based on your configuration in CMakeLists.txt. Please suggest a reason why CMake has become more popular than Makefile nowadays. You may want to compare build/Makefile with CMakeLists.txt. (5 marks)
CMake has become more popular than Makefile because it provides a higher-level, cross-platform abstraction that automatically handles platform-specific details. While CMakeLists.txt is concise and readable, the generated Makefile is complex and platform-specific. CMake eliminates the need to write different build scripts for different operating systems and compilers, making it easier to maintain and more portable across development environments.

### 7. How can you ensure that the program you compiled and sent to your colleagues and customers behaves the same way (functionally correct, can run without crashing) on your computer as it does on theirs? (10 marks)
To ensure consistent behavior across different systems, you should: (1) Use static linking for dependencies to avoid library version conflicts, (2) Specify exact compiler versions and flags in CMakeLists.txt, (3) Include all necessary runtime libraries in the distribution, (4) Test the program on target platforms before distribution, (5) Use containerization (Docker) to package the exact runtime environment, and (6) Provide clear installation instructions and system requirements documentation.

### 8. Specify your build environment: (5 marks)
- **Operating system and its version**: macOS Sequoia 15.0 (Darwin 24.5.0)
- **CMake version**: CMake 4.1.1

## Project Structure
```
HelloWorld/
├── CMakeLists.txt
├── src/
│   └── main.cpp
├── build/
│   ├── HelloWorld (executable)
│   └── [generated build files]
└── README.md
```

## Build Instructions
1. Create build directory: `mkdir build && cd build`
2. Configure project: `cmake ..`
3. Compile: `make`
4. Run: `./HelloWorld`

## Expected Output
```
CSCI3100 Hello, World!
```
