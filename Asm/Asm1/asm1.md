# CSCI3100: Software Engineering

### Assignment 1
## 1 CMake

(If you feel unfamiliar with the jargon or do not know C++, please do not feel very frustrated.
You are talented enough to solve this question after completing the prerequisites of this course.
This question does not require you to understand C++ syntax at all. Please follow the
instructions carefully, and the meanings of the jargon can be understood through common
sense and your basic knowledge of software development. The commands listed are for Linux;
however, Windows or OSX can also be your development environment if you can modify the
commands to suit your setup. Please feel free to contact us for explanations and discussions.
“Add oil”!)

CMake is a widely used build system generator that plays a crucial role in the software engineer-
ing toolchain. It is an open-source tool that automates the generation of build files for various
platforms. It allows developers to define the build process in a platform-independent man-
ner using a simple configuration file called CMakeLists.txt. CMake can generate native build
scripts for various environments, including Makefile for Unix/Linux, Visual Studio project files
for Windows, and XCode projects for OSX.

Key Features of CMake
- Cross-Platform Support: CMake supports multiple operating systems and compilers,
    making it easier to develop software that runs on different platforms without changing
    the build configuration.
- Out-of-Source Builds: CMake allows for out-of-source builds, meaning that the build
    files can be generated in a separate directory from the source code.
- Modular and Extensible: CMake supports modular project structures, enabling devel-
    opers to manage large codebases effectively. It also allows for the inclusion of external
    libraries and dependencies easily.
- Dependency Management: CMake can automatically handle dependencies between dif-
    ferent components of a project, ensuring that they are built in the correct order.
- Support for Testing: CMake integrates well with testing frameworks, allowing developers
    to define and run tests as part of the build process.
- Custom Commands Targets: CMake provides the ability to define custom commands
    and targets, enabling developers to automate various tasks beyond just building the
    software.

Let’s use CMake to compile a simple program. Please follow the steps of setting up a CMake
project, writing a basic C++ program, and compiling it using CMake.

Procedure:

1. Step 1: Create the Project Structure
    1. Create a new directory for your project calledHelloWorld.
    2. Inside the directoryHelloWorld, create the following structure:

```
1 HelloWorld/
2 |-- CMakeLists.txt
3 |-- src/
4 |-- main.cpp
```
2. Step 2: Write the Hello World Program
    1. Open the filemain.cppin your favourite text editor and add the following code:

```
1 // Can be compiled with: g++ -o HelloWorld main.cpp
2
3 #include <iostream>
4
5 int main(int argc, char** argv) {
6 std::cout << "CSCI3100 Hello, World!" << std::endl;
7 return 0;
8 }
```
3. Step 3: Create the CMake Configuration File
    1. Open the fileCMakeLists.txtfile and add the following content:

```
1 cmake_minimum_required(VERSION 3.10)
2
3 # Set the project name
```

```
4 project(HelloWorld)
5
6 # Specify the C++ standard
7 set(CMAKE_CXX_STANDARD 11)
8 set(CMAKE_CXX_STANDARD_REQUIRED True)
9
10 # Add the executable
11 add_executable(HelloWorld src/main.cpp)
```
4. Step 4: Build the Project
    1. Open a terminal and navigate to the directoryHelloWorld.
    2. Create and go into a directory calledbuild

```
1 mkdir build
2 cd build
```
3. Run CMake to configure the project:

```
1 cmake ..
```
4. Compile the project:

```
1 make
```
5. Step 5: Run the Program
    1.After the compilation is complete, you can run the program with the following
       command:

```
1 ./HelloWorld
```

2.You should see the output (Can you?):

```
1 CSCI3100 Hello, World!
```
Questions: (Answer in approximately 1-2 sentences with reasonable content for 5 marks)
1. What is the purpose of the fileCMakeLists.txt? (5 marks)
2. What does the command cmake ..do? Please elaborate. (5 marks)
3. Why is it important to specify the C++ standard in theCMakeLists.txt? (5 marks)
4. Explain why the CMake configuration fileCMakeLists.txt can be or cannot be considered as a kind of documentation (say, regarding the project structure, build configuration, library dependencies). (5 marks)
5. Why are Out-of-Source builds beneficial? (5 marks)
6. Before the build system CMake became available, Makefile was the standard method for configuring builds. CMake, in fact, generates the Makefile in the build directory for you based on your configuration in CMakeLists.txt. Please suggest a reason why CMake has become more popular than Makefile nowadays. You may want to compare build/Makefile with CMakeLists.txt. (5 marks)
7. How can you ensure that the program you compiled and sent to your colleagues and customers behaves the same way (functionally correct, can run without crashing) on
your computer as it does on theirs? (10 marks)
8. Specify your build environment: (5 marks)
    - Operating system and its version, e.g. Ubuntu - 22.
    - CMake version, e.g. CMake 3.

## 2 Submission
1. What to submit:
- Your answers written in an ASCII text file called README.md, to be put under the directory HelloWorld.
- Your whole directory HellowWorld, including the subdirectory build.

2. Pack the directory HelloWorld in a zip file named<Your student ID>.zip. E.g. if your student ID is 1234567890 , name the zip file as1234567890.zip
3. Submit the zip file to Blackboard