# Image Tools

独立的本地图片处理工程，负责格式转换、质量/目标体积压缩、尺寸约束、透明底色处理、
横纵拼接和网格宫格图。

## 边界

- 迁入：`toolbox.core.image.processing`、`toolbox.app.services.image_service`、图片页面。
- 不迁入：AI 去水印、视频下载、转写、会议和平台账号功能。
- 数据：只读输入文件，输出写入用户指定目录。

## 当前状态

已建立可安装的工程基线和边界测试。原安装包没有源码，图片算法和 PySide6 页面仍需从
原始源码仓库迁入，或根据验收用例重新实现。

运行状态命令：`image-tools status`。
