# CSCI3100 Assignment 1 - CMake Project

### Q1. What is the purpose of the file CMakeLists.txt? (5 marks)
It is a configuration file that define the properties of the project, compiler settings, source files and build targets. It allows CMake to understand the project structure and then create files for specific platform and compiler.

### 2. What does the command cmake .. do? Please elaborate. (5 marks)
This command configures the project by reading the CMakeLists.txt file. Then, it creates files, e.g. Makefile and CMakeCache.txt, in the current directory. Besides, Makefile is used to compile the project and translate high-level CMake configuration into native instructions.

### 3. Why is it important to specify the C++ standard in the CMakeLists.txt? (5 marks)
It is important since it can ensure consistent compilation behavior across different environments and compilers. The code can be guranteed to be compiled with the same features and standards of the programming language. It can prevent the problem of "it works on my machine" by eliminating compatibility issues.

### 4. Explain why the CMake configuration file CMakeLists.txt can be or cannot be considered as a kind of documentation (say, regarding the project structure, build configuration, library dependencies). (5 marks)
It can be considered as a kind of documentation since it describes the minimum CMake version required, project name, C++ standard and the executable target in a structured format.

### 5. Why are Out-of-Source builds beneficial? (5 marks)
Out-of-source builds are beneficial since they separate the source code from generated build artifacts, which then allows multiple build configurations to coexist. Moreover, it simplifies version control and reduces the risk of accidentally committing build artifacts.

### 6. Before the build system CMake became available, Makefile was the standard method for configuring builds. CMake, in fact, generates the Makefile in the build directory for you based on your configuration in CMakeLists.txt. Please suggest a reason why CMake has become more popular than Makefile nowadays. You may want to compare build/Makefile with CMakeLists.txt. (5 marks)
One of the major reason that CMake is more popular than Makefile is that CMake has cross-platform compatibility, which allows it to generate native build files for various systems and compilers, making it easier to maintain and more portable across development environments. CMakeLists.txt is concise and readable, however, the generated Makefile is complex and platform-specific. 

### 7. How can you ensure that the program you compiled and sent to your colleagues and customers behaves the same way (functionally correct, can run without crashing) on your computer as it does on theirs? (10 marks)
The following actions should be done to ensure the program can run on others' computers:
- Use static linking for dependencies to avoid library version conflicts
- Specify the compiler versions and flags in CMakeLists.txt
- Include all necessary runtime libraries in the distribution
- Use containerization, e.g. Docker, to package the exact runtime environment
- Provide clear installation instructions and system requirements documentation

### 8. Specify your build environment: (5 marks)
- **Operating system and its version**: macOS Sequoia 15.0 (Darwin 24.5.0)
- **CMake version**: CMake 4.1.1