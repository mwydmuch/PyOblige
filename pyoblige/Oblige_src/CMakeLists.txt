cmake_minimum_required(VERSION 3.24)
project(Oblige LANGUAGES CXX)

# The Python wrapper only needs batch mode. Leave FLTK and the desktop UI
# out of the executable and use the bundled versions of Lua, glBSP and PhysFS.
if(MINGW)
    set(ZLIB_USE_STATIC_LIBS ON)
endif()
find_package(ZLIB REQUIRED)

file(GLOB lua_sources CONFIGURE_DEPENDS lua_src/*.cc)
list(FILTER lua_sources EXCLUDE REGEX "/(lua|luac|print)\\.cc$")
file(GLOB engine_sources CONFIGURE_DEPENDS
    ajpoly_src/*.cc glbsp_src/*.cc
    gui/csg_*.cc gui/dm_*.cc gui/g_*.cc gui/img_*.cc
    gui/q_*.cc gui/sys_*.cc gui/tx_*.cc gui/vis_*.cc
)

add_executable(Oblige
    ${lua_sources} ${engine_sources}
    gui/main.cc gui/m_addons.cc gui/m_cookie.cc gui/m_lua.cc gui/m_trans.cc
    gui/lib_argv.cc gui/lib_file.cc gui/lib_signal.cc gui/lib_util.cc
    gui/lib_grp.cc gui/lib_pak.cc gui/lib_tga.cc gui/lib_wad.cc gui/lib_zip.cc
    physfs_src/arch_dir.cc physfs_src/arch_zip.cc physfs_src/byteorder.cc
    physfs_src/physfs.cc physfs_src/unicode.cc
)
set_target_properties(Oblige PROPERTIES CXX_STANDARD 14 CXX_STANDARD_REQUIRED YES)
target_include_directories(Oblige PRIVATE lua_src glbsp_src ajpoly_src physfs_src)
target_compile_definitions(Oblige PRIVATE OBLIGE_BATCH_ONLY LUA_ANSI INLINE_G=inline)
target_link_libraries(Oblige PRIVATE ZLIB::ZLIB)

if(WIN32)
    target_sources(Oblige PRIVATE physfs_src/sys_win.cc)
    target_compile_definitions(Oblige PRIVATE WIN32)
    if(MINGW)
        target_link_options(Oblige PRIVATE -static)
    endif()
else()
    target_sources(Oblige PRIVATE physfs_src/sys_unix.cc physfs_src/sys_posix.cc)
    target_compile_definitions(Oblige PRIVATE UNIX LUA_USE_MKSTEMP)
endif()

install(FILES ../__init__.py ../oblige.py ../wad_configs.py DESTINATION oblige)
install(TARGETS Oblige RUNTIME DESTINATION oblige/Oblige_src)
install(DIRECTORY addons data engines games language modules scripts
        DESTINATION oblige/Oblige_src)
