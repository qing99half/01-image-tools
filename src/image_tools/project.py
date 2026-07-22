"""这个文件先记录工程负责什么，后面迁移功能时可以照着检查。"""

PROJECT = {
    "name": "基础图片工具",
    "capabilities": ["格式转换", "图片压缩", "尺寸约束", "图片拼接", "网格宫格图"],
    "source_modules": [
        "toolbox.core.image.processing",
        "toolbox.app.services.image_service",
        "toolbox.ui.pages.image_pages",
    ],
    "excluded": ["AI 去水印", "视频处理", "转写", "平台账号自动化"],
}
