# 万佛殿｜A14–W02 工程审核附件

依据 PO 公开上传授权，保留独立审核分支中的 7 份原始 Blender 工作场景、4 张模型审核图、W01/W02 数值复核及历史工程记录。此处所有模型均保持原二进制，不更改基线或批准范围。A14 仅视觉批准，A15/A15-R01/A15-R02 均为未批准诊断。W01/W02 仅复核，W03 待授权。主分支、Master、Registry 均不调整。

## 文件与验证

- `PROJECT_STATE.md` 当前状态摘要。详细状态在 `engineering/W02/PROJECT_STATE.md`。
- `figures/` 四张直接基于实际模型的 W01、W02 审核图。
- `engineering/` 73 份复跑输入及历史记录，含七份 BLEND；附两份完整状态文本。
- 为便于 GitHub 传输，四份近 10 MB 的网格 JSON 使用独立 XZ 无损压缩。解压后原路径、文件名及字节保持一致。
- `PUBLIC_SHA256SUMS` 是此目录公开附件的传输哈希清单。
- `engineering/SHA256SUMS` 是原 73 份工程文件的哈希清单（压缩数据以解压后的原文件为准）。
- 不含测绘报告原书、原图或其他私人材料。引用测绘页码和证据边界保留，需原始资料的制图脚本须由持有合法原书者自行运行。公开工程复算与模型重开无需原书。

在本目录中执行：

```sh
sha256sum -c PUBLIC_SHA256SUMS
cd engineering
find . -name '*.json.xz' -exec xz -dk {} \;
sha256sum -c SHA256SUMS
bash W01/retest.sh
bash W02/retest.sh
```

复跑环境：Python 3.12、Blender 4.3.2、NumPy、Manifold3D 4.0.0、Shapely 2.2.0；详见各期状态文件。脚本仅用于解包副本，勿覆盖正式原文件。原 1695 件未改变、历史 288 对旧交叠未消解、W01/W02 几何诊断可重现且工程仍受阻。
