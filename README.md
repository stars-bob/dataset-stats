# Dataset Statistics Hub

开源数据集汇总与统计项目。收集 HuggingFace 上主流数据集的核心元信息，**不存储原始数据**。

## 数据集清单

| 数据集 | 组织 | 样本数 | 大小 | 主要用途 | 许可证 |
|--------|------|--------|------|----------|--------|
| [Fineweb-Edu-Chinese-V2.1](./datasets/opencsg-fineweb-edu-chinese-v2.1.yaml) | OpenCSG | 100M-1B | ~2.4 TB | 中文教育预训练 | Apache-2.0 |
| [FineWeb-Edu 100BT (Shuffled)](./datasets/huggingfacefw-fineweb-edu-100bt-shuffled.yaml) | HuggingFaceFW | 102M | ~303 GB | 英文教育预训练 | ODC-BY |
| [OpenWebMath](./datasets/open-web-math-open-web-math.yaml) | open-web-math | 6.3M | ~57 GB | 数学领域预训练 | ODC-BY |
| [MathPile](./datasets/gair-mathpile.yaml) | GAIR | 8.9B tokens | ~28 GB | 数学领域预训练 | CC-BY-NC-SA-4.0 |
| [TigerBot Pretrain Chinese](./datasets/tigerresearch-pretrain-zh.yaml) | TigerResearch | 16.9M | ~58 GB | 中文通用预训练 | Apache-2.0 |
| [WanJuan (原版)](./datasets/wanjuan-NOT-FOUND.yaml) | - | N/A | N/A | - | - |

## 目录结构

```
.
├── datasets/           # 数据集统计信息 (YAML)
│   ├── opencsg-fineweb-edu-chinese-v2.1.yaml
│   ├── huggingfacefw-fineweb-edu-100bt-shuffled.yaml
│   ├── open-web-math-open-web-math.yaml
│   ├── gair-mathpile.yaml
│   ├── tigerresearch-pretrain-zh.yaml
│   └── wanjuan-NOT-FOUND.yaml
├── cache/             # 元数据缓存目录 (gitignored)
├── scripts/           # 数据收集脚本
└── README.md
```

## 统计字段说明

每个数据集的 YAML 文件包含：

1. **基础信息** - 名称、作者、许可证、官方链接
2. **样本统计** - 训练/验证/测试集划分、总数
3. **数据集大小** - 下载大小、解压后大小 (GB)
4. **Token统计** - 总token数、平均每样本token数
5. **格式与Schema** - 文件格式、字段定义、提取规则
6. **数据来源** - 原始数据源、清洗流程、制作目的
7. **元信息** - 创建日期、语言、下载量、引用论文

## 使用原则

- ❌ **不下载完整原始数据** - 只收集元信息
- ✅ **YAML统计文件入Git** - 便于版本控制和协作
- ⚠️ **缓存目录忽略** - 临时下载的样本放 `cache/` (已.gitignore)
- 🔒 **遵守许可证** - 使用数据前务必检查许可证限制

## 添加新数据集

```bash
# 使用脚本获取元信息
python scripts/fetch_stats.py --dataset "org/dataset-name"

# 手动创建 YAML 文件
cp datasets/TEMPLATE.yaml datasets/new-dataset.yaml
```

## 数据来源

- 所有数据集信息来自 [HuggingFace Hub](https://huggingface.co/datasets)
- 使用 HuggingFace API: `https://huggingface.co/api/datasets/{name}`

## 注意事项

- **MathPile** 为非商业许可 (CC-BY-NC-SA-4.0)，有商业版本可用
- **WanJuan (原版)** 未在 HuggingFace 找到，可能需要通过其他渠道申请
- 数据集大小和样本数会随时间变化，建议定期更新
