Steps to install ...

These steps have been applied to Julia version 1.12.5+0.x64.w64.mingw32

See https://julialang.org/downloads/

Open and CMD box and type

    winget install --name Julia --id 9NJNWW8PVKMN -e -s msstore

Then start julia

    julia

and type after the Julia> prompt:

    import Pkg; Pkg.add("Arrow")
    Pkg.add("JuMP")
    Pkg.add("HiGHS")

Then exit Julia with Ctrl-D and start a julia program file

    julia mip_ext.jl










