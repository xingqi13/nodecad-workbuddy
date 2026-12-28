# NodeCAD 建筑节点大样助手

NodeCAD 1.8.0 可从三层办公楼的中文条件表或 JSON 选出 13 张建筑节点大样中的一张或多张，独立生成可编辑 DXF 和原生尺寸复量表。可按同一樘窗核对洞宽、窗框和安装缝，也可把楼梯踏步与扶手放在一起校核。另支持成套建筑工作样图、按参数改版和旧 DXF 单处说明修改。

[开箱工场官网](https://openboxstudio.cn/) · [NodeCAD 产品说明](https://openboxstudio.cn/products/nodecad) · [反馈使用问题](https://openboxstudio.cn/feedback?product=nodecad)

## 下载

[WorkBuddy 商城上传专用包 1.8.0](store/nodecad-workbuddy.zip) 采用两级目录，供平台上传校验。商城审核与上架状态以原商品页为准。解压后按包内 SKILL.md 使用，入口为 details.py 和 catalog/catalog.py。SHA-256 为 78510e8370c0b8934ce6a9f0651f19f3c78d81543f6423e2ae2ace43626451b2。

| 使用环境 | 技能包 | 加载方式 |
| --- | --- | --- |
| WorkBuddy 1.8.0 | [nodecad-workbuddy.zip](nodecad-workbuddy.zip) | 在技能页选择导入本地 ZIP。需要头像时可取用 [PNG](nodecad-avatar.png)。 |
| Codex 1.8.0 | [nodecad-codex.zip](nodecad-codex.zip) | 解压，将 `nodecad` 目录放入技能目录。 |

## 按部位出大样

试着说“用花园办公楼示例，单出同一樘窗的上口、窗台和左右侧口。列出洞宽、框宽和两侧安装缝，附尺寸复量表。”

| 部位 | 建施图号 | 核对内容 |
| --- | --- | --- |
| 南外墙与窗 | 36、51、55 | 窗号、窗台标高、预留洞宽与框边安装缝 |
| 檐沟与勒脚 | 52、54 | 檐口外皮、沟体、室外高差、散水和防潮收口 |
| 湿区 | 53、56 | 门槛、地漏标高、降板、套管及环隙 |
| 独立构造示例 | 57、58、59、60 | 外墙变形缝、平屋面女儿墙、地下墙脚施工缝和外墙穿管 |
| 楼梯 | 61、62 | 首末步、平台、扶手坡度、定位和回墙余量 |

可在 `--sheets` 后只列需要的图号。建施-57 至 60 的构造条件独立试设，是否适用于主体须另行确认。合成样例只供练习与深化，实际工程请按项目条件校审。命令和适用范围见解压后的 `building/节点大样.md`。

## 先试一套图

| 任务 | 输出内容 |
| --- | --- |
| 单层直排建筑 | 11 张主图，含平立剖、屋顶、门窗、地面、吊顶、入口坡道和节点。可选两张场地图。 |
| 三层办公楼 | 14 张图，含各层平面、屋顶、四面立面、两道剖面、门窗及房间明细和三张楼梯详图。 |
| 独立节点与卫生间 | 32 类参数化建筑节点。另有卫生间样例，每组 3 张图，需自行核对与主楼的接驳。 |
| 新版与旧图 | 同一工程按条件表改版时核对旧目录和变更清单。旧 DXF 的单处文字修改可预览，另存后复核原件和输出。 |

可直接告诉助手“用单层 A 示例条件出一套 13 张 DXF，含两张假定场地图，核对图册和门窗表”。也可以复制 `building/brief/examples` 中的表格，按 `building/brief/使用说明.md` 编辑并保存为 UTF-8 CSV。单层为 2 至 4 开间，三层办公楼为中走廊、双端楼梯、五个中间开间。异形平面和任意旧 DWG 改造超出自动生成范围。

图纸用于施工图深化和专业校审。示例场地、尺寸和构造均为假定。用于实际工程前，须核实场地、建筑功能、结构、消防疏散、无障碍、节能、防水和设备等条件，按项目适用标准完成专业校审与签发。自动复量仅覆盖包内列明的检查项。

## 单独画节点或改旧图

- **旧图局改**　“左右两处都写着窗台做法，先帮我定位，只把左边这一处改成窗台详图，右边别动。另存后复核。”
- **外窗成对绘制**　“画同一樘窗的上口和窗台。过梁宽 200，压顶宽 240，外边齐平，框外边往里 90，向外排水 5%，其他参数按示例。出图后复量。”
- **地材追改**　“木地板改成 17 毫米，只调整木侧找平层，保持两侧完成面齐平。”

旧图功能支持 UTF-8 文本 DXF 中普通共享块内的单行 TEXT。建议用副本，先查原文和插入路径，再预览、另存并复核其他引用。遇到多处匹配需说明位置。裁剪、动态块、复杂嵌套等情况可能被拦截。DWG 需先用原生 CAD 从副本导出 DXF。详见包内 `references/instance-edit.md`。

## 本地运行

Python 3.11 或更高版本。DXF 工具依赖 ezdxf 1.4.5。可在独立环境按 `scripts/requirements.txt` 安装。地材 SVG 示例只需 Python 标准库。在解压后的 `nodecad` 目录执行，输出请使用未占用的新路径。

```bash
python -B -X utf8 scripts/preflight.py
python -B -X utf8 building/details.py draw building/office/garden.json --sheets 36 51 55 --out window-details
python -B -X utf8 building/details.py check window-details
python -B -X utf8 building/work.py check "building/brief/examples/单层-A.csv"
python -B -X utf8 building/work.py draw "building/brief/examples/单层-A.csv" --out first
python -B -X utf8 building/work.py check first
python -B -X utf8 building/work.py draw "building/brief/林溪改版.csv" --previous first --out second
python -B -X utf8 building/work.py check second
python -B -X utf8 building/catalog/tool/catalog.py list
python -B -X utf8 scripts/window_pair.py draw --width 240 --head-width 200 --frame-x 90 --slope 5 --out A
python -B -X utf8 scripts/window_pair.py check --head A/head.dxf --sill A/sill.dxf --params A/window.json
python -B -X utf8 scripts/floor_section.py --params examples/floor-study.json --out floor.svg
```

成套图默认输出 DXF。若需另存 DWG 和 A3 电子图册，先执行 `python -B -X utf8 building/native3/plot.py --check-env`。测试环境为 Windows、简体中文 AutoCAD 2021、DWG To PDF.pc3、monochrome.ctb、中文仿宋和黑体、pdftoppm 及 `building/requirements.txt` 所列 Python 依赖。预检通过后在大样或成套出图的 draw 命令末尾加 `--cad`，选择新的输出目录。详见 `building/README.md`。

准备好授权的 DXF 副本后，可先用只读检索查找文字。以下 `source.dxf` 需换成自己的文件。

```bash
python -B -X utf8 scripts/old_note.py scan source.dxf --expect "窗台做法"
```

其他入口包括女儿墙、屋面泛水、窗眉、外窗台和地材交接。具体参数、边界及复量方法见包内 `references/tools.md`。示例数字仅用于练习。实际设计、规范适用性、字体和出图效果需结合项目条件在目标 CAD 中复核。

## 重新构建

在仓库根目录执行 `python build_packages.py`，默认读取仓库中的 WorkBuddy 源码包，在新建的 `dist` 目录生成两个 ZIP。如需从解压后的 WorkBuddy 目录构建，可运行 `python build_packages.py --source nodecad --out dist-local`。构建脚本只收录指定的 247 个文件，排除项目私图、图集、测试输出及字库。

## 下载包 SHA-256

- `nodecad-workbuddy.zip`　`95cc290ad46964ffc850e6d1147d6e0c7ed005f6fe5ddacac2bac73b856008d2`
- `nodecad-codex.zip`　`9d34d7cd7fbe761ac4bc6d085afa0db496fe99663de6fe81b919a68d9d2b25f9`

## 许可

代码和本仓库原创文档使用 MIT 许可，见 [LICENSE](LICENSE)。第三方依赖遵循各自许可。图集、规范原文、工程图纸和字体由使用者按需取得授权。
