import json

from .project import PROJECT


def main() -> None:
    # 目前先显示工程信息，实际图片命令会在迁移源码时加入。
    print(json.dumps(PROJECT, ensure_ascii=False, indent=2))
