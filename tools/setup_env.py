#!/usr/bin/env python3
"""Set up a fresh Ubuntu/Debian x86-64 machine (a cloud session) to build and test c47-cg.

    python3 tools/setup_env.py [TOOLCHAIN_DIR]

1. apt packages for the PC side (upstream's generators and the PC test build), if missing.
2. xlsxio_xlsx2csv (upstream's font generator calls it; not packaged), built from source into
   /usr/local, if missing.
3. The CG50 toolchain (fxSDK, gint, fxlibc, sh-elf-gcc), if `sh-elf-gcc` isn't on PATH:
   unpacked into ~/.local from TOOLCHAIN_DIR/cg-toolchain.tar.xz, a prebuilt archive kept in
   the private repo fxprgm/cg-toolchain (default TOOLCHAIN_DIR: ../cg-toolchain, a clone of it
   next to this repo). Without it, build the toolchain with GiteaPC (CLAUDE.md, an hour or more).
4. gint's fix for the new fx-CG50 display (upstream commit 2700096, not in gint 2.11.0: without
   it the add-in shows a dark screen on fx-CG50s sold with OS 3.81): if the installed gint
   lacks it (an older archive, or the release workflow's cached toolchain), gint 2.11.0 is
   rebuilt with that commit cherry-picked, from Planet Casio's forge.
5. Prints the versions it ends up with.

Needs root (apt, /usr/local) and network access to the package mirrors, GitHub and gitlab.com.
"""
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCAL = os.path.expanduser("~/.local")

APT = ["meson", "ninja-build", "pkg-config", "cmake", "make", "gcc", "git", "xz-utils",
       "libfreetype-dev", "libgmp-dev", "libgtk-3-dev", "libminizip-dev", "libexpat1-dev",
       "python3-pil"]


def run(cmd, **kw):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def have(cmd):
    return shutil.which(cmd) is not None


def apt():
    missing = [p for p in APT if subprocess.run(["dpkg", "-s", p], capture_output=True).returncode]
    if not missing:
        print("apt: all present")
        return
    env = dict(os.environ, DEBIAN_FRONTEND="noninteractive")
    if subprocess.run(["apt-get", "install", "-y", "-q"] + missing, env=env).returncode:
        run(["apt-get", "update", "-q"], env=env)
        run(["apt-get", "install", "-y", "-q"] + missing, env=env)


def xlsxio():
    if have("xlsxio_xlsx2csv"):
        print("xlsxio_xlsx2csv: present")
        return
    tmp = tempfile.mkdtemp(prefix="xlsxio-")
    try:
        run(["git", "clone", "-q", "--depth", "1", "https://github.com/brechtsanders/xlsxio", tmp + "/src"])
        run(["cmake", "-S", tmp + "/src", "-B", tmp + "/b", "-DBUILD_SHARED=OFF",
             "-DBUILD_DOCUMENTATION=OFF", "-DBUILD_EXAMPLES=OFF", "-DWITH_LIBZIP=OFF",
             "-DCMAKE_INSTALL_PREFIX=/usr/local",
             # xlsxio asks for CMake < 3.5, which CMake 4 refuses unless told this
             "-DCMAKE_POLICY_VERSION_MINIMUM=3.5"], stdout=subprocess.DEVNULL)
        run(["cmake", "--build", tmp + "/b", "-j", str(os.cpu_count() or 2)], stdout=subprocess.DEVNULL)
        run(["cmake", "--install", tmp + "/b"], stdout=subprocess.DEVNULL)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def toolchain(src):
    if have("sh-elf-gcc"):
        print("CG50 toolchain: present")
        return
    archive = os.path.join(src, "cg-toolchain.tar.xz")
    if not os.path.isfile(archive):
        sys.exit(f"no CG50 toolchain and no {archive}: clone fxprgm/cg-toolchain there, "
                 "or build the toolchain with GiteaPC (CLAUDE.md)")
    if os.path.realpath(LOCAL) != "/root/.local":
        print(f"warning: the archive's paths are /root/.local, this is {LOCAL}")
    os.makedirs(LOCAL, exist_ok=True)
    run(["tar", "-xJf", archive, "-C", LOCAL])
    bin_ = os.path.join(LOCAL, "bin")
    if bin_ not in os.environ.get("PATH", "").split(":"):
        print(f"note: add {bin_} to PATH")


GINT = "https://git.planet-casio.com/Lephenixnoir/gint.git"
GINT_BASE = "badbd0fd2bd8"  # gint 2.11.0, the toolchain's
GINT_PICKS = ["2700096"]    # r61524: support for latest 2025 bootcode with new displays


def gint_fix(env):
    lib = os.path.join(LOCAL, "share/fxsdk/sysroot/sh3eb-elf/lib/libgint-cg.a")
    with open(lib, "rb") as f:
        if b"r61524_get_version" in f.read():
            print("gint: has the new-display fix")
            return
    print(f"gint: rebuilding {GINT_BASE} + {' '.join(GINT_PICKS)} (the new-display fix)")
    tmp = tempfile.mkdtemp()
    try:
        src = os.path.join(tmp, "gint")
        for attempt in range(5):  # Planet Casio's forge sometimes answers 503
            if subprocess.run(["git", "clone", "-q", GINT, src]).returncode == 0:
                break
            shutil.rmtree(src, ignore_errors=True)
            subprocess.run(["sleep", "30"])
        else:
            sys.exit("gint: cannot clone " + GINT)
        git = ["git", "-C", src, "-c", "user.name=setup", "-c", "user.email=setup@localhost"]
        run(git + ["checkout", "-q", "-b", "newdisplay", GINT_BASE])
        for c in GINT_PICKS:
            run(git + ["cherry-pick", c])
        for v in ("cg", "fxg3a"):
            for step in (["-c"], [], ["install"]):
                run(["fxsdk", "build-" + v] + step, cwd=src, env=env, stdout=subprocess.DEVNULL)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    with open(lib, "rb") as f:
        if b"r61524_get_version" not in f.read():
            sys.exit("gint: rebuilt, but the fix is not in " + lib)


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(ROOT), "cg-toolchain")
    apt()
    xlsxio()
    toolchain(src)
    env = dict(os.environ, PATH=os.path.join(LOCAL, "bin") + ":" + os.environ.get("PATH", ""))
    gint_fix(env)
    for cmd in (["sh-elf-gcc", "--version"], ["fxsdk", "--version"], ["meson", "--version"]):
        r = subprocess.run(cmd, env=env, capture_output=True, text=True)
        print(f"{cmd[0]}: {(r.stdout or r.stderr).splitlines()[0] if (r.stdout or r.stderr) else 'missing'}")


if __name__ == "__main__":
    main()
