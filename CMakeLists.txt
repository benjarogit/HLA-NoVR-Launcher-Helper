cmake_minimum_required(VERSION 3.16)

project(HLA-NoVR-Launcher-Helper LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_executable(HLA-NoVR-Launcher-Helper main.cpp)

include(GNUInstallDirs)
if(UNIX)
    target_link_libraries(HLA-NoVR-Launcher-Helper PRIVATE X11)
    # Keep the existing build-tree name used by the X11 fixture.
    install(PROGRAMS $<TARGET_FILE:HLA-NoVR-Launcher-Helper>
        DESTINATION ${CMAKE_INSTALL_BINDIR}
        RENAME HLA-NoVR-Launcher-Helper-Linux)
else()
    if(MINGW)
        # Distribute a single helper without a separate MinGW runtime.
        target_link_options(HLA-NoVR-Launcher-Helper PRIVATE -static)
    endif()
    install(TARGETS HLA-NoVR-Launcher-Helper
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR})
endif()

option(NOVR_UPDATE_TEST "Build the private launcher update fixture" OFF)
if(WIN32 AND NOVR_UPDATE_TEST)
    add_executable(update-target EXCLUDE_FROM_ALL tests/update-target.cpp)
endif()
