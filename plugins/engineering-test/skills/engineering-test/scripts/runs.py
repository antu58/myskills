"""在 Git 项目根执行；只管理本工具创建的单次测试记录。"""

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from uuid import uuid4

ROOT = Path("tests/.runs")
IGNORE = Path(".gitignore")
RULE = b"/tests/.runs/"
ID = re.compile(r"[0-9]{8}T[0-9]{6}Z-[0-9a-f]{32}")
ACTIVE = ".engineering-test-active"
DONE = ".engineering-test-finished"


def git(*args):
    return subprocess.run(["git", *args], stdout=subprocess.PIPE, check=True).stdout


def check_directory(path):
    if (path.is_symlink() or path.resolve() != path.absolute() or os.path.ismount(path)
            or (path.exists() and not path.is_dir()) or (path / ".git").exists()):
        raise ValueError(f"非普通项目目录：{path}")


def verify(init):
    root = os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\n"))
    if not Path(root).samefile(Path.cwd()):
        raise ValueError("请从 Git 项目根执行")
    check_directory(ROOT.parent)
    check_directory(ROOT)
    if git("ls-files", "-z", "--", ROOT.as_posix()):
        raise ValueError("tests/.runs 已有 Git 跟踪项；请人工审查，未修改索引")
    if IGNORE.is_symlink() or (IGNORE.exists() and (
            not IGNORE.is_file() or IGNORE.stat().st_nlink != 1)):
        raise ValueError("根 .gitignore 不是独立普通文件")
    data = IGNORE.read_bytes() if IGNORE.exists() else b""
    if RULE not in data.splitlines():
        if not init:
            raise ValueError("根 .gitignore 缺少 /tests/.runs/；请先授权执行 init")
        with IGNORE.open("ab") as file:
            newline = b"\r\n" if b"\r\n" in data else b"\n"
            separator = newline if data and not data.endswith(b"\n") else b""
            file.write(separator + RULE + newline)
    try:
        git("check-ignore", "--no-index", "-q", "--", "tests/.runs/")
    except subprocess.CalledProcessError:
        raise ValueError("/tests/.runs/ 忽略失效，请检查冲突规则") from None


def state(path):
    check_directory(path)
    for marker, status in ((ACTIVE, "active"), (DONE, "finished")):
        flag = path / marker
        if flag.is_symlink():
            return "unknown"
        if flag.exists():
            return status if flag.is_file() else "unknown"
    return "unknown"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for name in ("init", "start", "list", "finish", "clean"):
        command = commands.add_parser(name)
        if name in ("finish", "clean"):
            command.add_argument("id")
        if name == "clean":
            command.add_argument("--yes", action="store_true", help="确认删除此已结束的运行目录")
    args = parser.parse_args()
    verify(args.action == "init")
    if args.action == "init":
        print("已验证 /tests/.runs/")
    elif args.action == "start":
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        path = ROOT / f"{stamp}-{uuid4().hex}"
        path.mkdir(mode=0o700, parents=True, exist_ok=False)
        (path / ACTIVE).touch(exist_ok=False)
        print(path.absolute())
    elif args.action == "list":
        if not ROOT.exists():
            return
        for path in sorted(ROOT.iterdir()):
            if ID.fullmatch(path.name):
                print(state(path), path)
    else:
        if not ID.fullmatch(args.id):
            raise ValueError("只接受单个完整运行 ID")
        path = ROOT / args.id
        status = state(path)
        if args.action == "finish" and status == "active":
            (path / ACTIVE).rename(path / DONE)
        elif args.action == "clean" and status == "finished":
            if args.yes:
                shutil.rmtree(path)
                print("已清理", path)
            else:
                print("仅预览：将删除此目录及其内容", path.absolute())
        else:
            raise ValueError(f"拒绝 {args.action}：{path} 状态为 {status}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"警告：{error}；请停止操作，勿向其他目录写入记录。")
