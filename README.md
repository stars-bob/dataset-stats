# Dataset Statistics Hub

开源数据集汇总与统计项目。收集HuggingFace上主流数据集的核心元信息，不存储原始数据。

## 目录结构

```
.
├── datasets/           # 数据集统计信息 (JSON/YAML)
├── cache/             # 元数据缓存目录 (gitignored)
├── scripts/           # 数据收集脚本
└── README.md
```

## 收集字段

每个数据集的统计信息包括：
1. **样本数量** - 训练/验证/测试集划分
2. **数据集大小** - 总大小(GB)
3. **格式与提取规则** - 文件格式、schema、加载方式
4. **Token数量** - 如有提供
5. **制作规则** - 来源、清洗流程、目的
6. **其他元信息** - 许可证、创建者、更新日期等

## 使用方式

```bash
# 添加新数据集统计
python scripts/fetch_stats.py --dataset "organization/dataset-name"
```

## 原则

- ❌ 不下载完整原始数据
- ✅ 只收集元信息和统计数字
- ⚠️ 如需探测，单个数据集最多下载1GB样本
