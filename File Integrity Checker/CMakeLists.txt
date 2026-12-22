cmake_minimum_required(VERSION 3.16)
project(FileIntegrityChecker VERSION 0.1 LANGUAGES CXX)

find_package(Qt6 REQUIRED COMPONENTS Widgets)
find_package(OpenSSL REQUIRED)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_AUTOMOC ON)
set(CMAKE_AUTOUIC ON)
set(CMAKE_AUTORCC ON)

add_executable(fic
    main.cpp
    filehasher.cpp
    filehasher.h
)

target_link_libraries(fic PRIVATE Qt6::Widgets OpenSSL::Crypto)

if (UNIX)
    target_compile_options(fic PRIVATE -Wall -Wextra)
endif()
