cmake_minimum_required(VERSION 3.10)
project(fic VERSION 0.1 LANGUAGES CXX)

find_package(OpenSSL REQUIRED)

add_executable(fic main.cpp)

target_link_libraries(fic PRIVATE OpenSSL::Crypto)

set_target_properties(fic PROPERTIES
    CXX_STANDARD 17
    CXX_STANDARD_REQUIRED ON
    CXX_EXTENSIONS OFF
)
