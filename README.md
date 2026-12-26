# NodeCAD 建筑节点大样助手

NodeCAD 按中文要求生成建筑节点方案 DXF，支持就同一份图继续调整、复量和核对。1.5.2 增加旧 DXF 共享图块内单处文字修改。项目原件、图集、字库和测试图均不随技能分发。

[开箱工场官网](https://openboxstudio.cn/) · [NodeCAD 产品说明](https://openboxstudio.cn/products/nodecad) · [反馈使用问题](https://openboxstudio.cn/feedback?product=nodecad)

## 下载

| 使用环境 | 技能包 | 加载方式 |
| --- | --- | --- |
| WorkBuddy 1.6.1 | [nodecad-workbuddy.zip](nodecad-workbuddy.zip) | 在技能页选择导入本地 ZIP。需要头像时可取用 [PNG](nodecad-avatar.png)。 |
| Codex 1.5.3 | [nodecad-codex.zip](nodecad-codex.zip) | 解压，将 `nodecad` 目录放入技能目录。 |

WorkBuddy 1.6.1 支持外窗节点绘制与复量、指定实例的文字局改，并改进首次使用时的参数确认。完整交付后可从开发者资料进入官网反馈，不会自动上传图纸或对话。仓库中的 Codex 下载包仍为 1.5.3。

WorkBuddy ZIP 的 SHA-256 为 `27d84e65da0445f9bfb66fbd406e716fe6a1f761a8daf90ec4ae0e3ca17333ae`。

## 先试一个任务

- **旧图局改**　“左右两处都写着窗台做法，先帮我定位，只把左边这一处改成窗台详图，右边别动。另存后复核。”
- **外窗成对绘制**　“画同一樘窗的上口和窗台。过梁宽 200，压顶宽 240，外边齐平，框外边往里 90，向外排水 5%，其他参数按示例。出图后复量。”
- **地材追改**　“木地板改成 17 毫米，只调整木侧找平层，保持两侧完成面齐平。”

旧图功能支持 UTF-8 文本 DXF 中普通共享块内的单行 TEXT。建议用副本，先查原文和插入路径，再预览、另存并复核其他引用。遇到多处匹配需说明位置。裁剪、动态块、复杂嵌套等情况可能被拦截。DWG 需先用原生 CAD 从副本导出 DXF。详见包内 `references/instance-edit.md`。

## 本地运行

Python 3.11 或更高版本。DXF 工具依赖 ezdxf 1.4.5。可在独立环境按 `scripts/requirements.txt` 安装。地材 SVG 示例只需 Python 标准库。在解压后的 `nodecad` 目录执行，输出请使用未占用的新路径。

```bash
python -B -X utf8 scripts/preflight.py
python -B -X utf8 scripts/window_pair.py draw --width 240 --head-width 200 --frame-x 90 --slope 5 --out A
python -B -X utf8 scripts/window_pair.py check --head A/head.dxf --sill A/sill.dxf --params A/window.json
python -B -X utf8 scripts/floor_section.py --params examples/floor-study.json --out floor.svg
```

准备好授权的 DXF 副本后，可先用只读检索查找文字。以下 `source.dxf` 需换成自己的文件。

```bash
python -B -X utf8 scripts/old_note.py scan source.dxf --expect "窗台做法"
```

其他入口包括女儿墙、屋面泛水、窗眉、外窗台和地材交接。具体参数、边界及复量方法见包内 `references/tools.md`。示例数字仅用于练习。实际设计、规范适用性、字体和出图效果需结合项目条件在目标 CAD 中复核。

## 重新构建

在仓库根目录执行 `python build_packages.py`，默认读取仓库中的 WorkBuddy 源码包，在新建的 `dist` 目录生成两个 ZIP。如需从解压后的 WorkBuddy 目录构建，可运行 `python build_packages.py --source nodecad --out dist-local`。构建脚本只收录指定的 33 个文件。

## 许可

代码和本仓库原创文档使用 MIT 许可，见 [LICENSE](LICENSE)。第三方依赖遵循各自许可。图集、规范原文、工程图纸和字体由使用者按需取得授权。
