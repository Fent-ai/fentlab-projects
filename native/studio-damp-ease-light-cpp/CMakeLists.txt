cmake_minimum_required(VERSION 3.20)
project(GestureLight LANGUAGES CXX)

add_executable(light main.cpp logic.cpp logic.hpp)
target_compile_features(light PRIVATE cxx_std_20)
set_target_properties(light PROPERTIES CXX_EXTENSIONS OFF)

include(CTest)
if(BUILD_TESTING)
    find_package(Python3 3.9 REQUIRED COMPONENTS Interpreter)
    foreach(check IN ITEMS example empty boundaries artifacts)
        add_test(
            NAME light.${check}
            COMMAND "${Python3_EXECUTABLE}" -I -B "${CMAKE_CURRENT_SOURCE_DIR}/response.py"
                    --check "$<TARGET_FILE:light>" --case "${check}"
        )
        set_tests_properties(light.${check} PROPERTIES TIMEOUT 10)
    endforeach()
endif()
