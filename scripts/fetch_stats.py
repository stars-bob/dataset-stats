#!/usr/bin/env python3
"""
数据集元信息收集脚本
不下载完整数据，只获取元信息和统计
"""

import argparse
import json
import os
import sys
import subprocess
from pathlib import Path
from typing import Optional
import requests


def get_dataset_info(dataset_name: str) -> Optional[dict]:
    """从 HuggingFace API 获取数据集元信息"""
    url = f"https://huggingface.co/api/datasets/{dataset_name}"
    try:
        resp = requests.get(url, timeout=30)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        print(f"Error fetching info for {dataset_name}: {e}")
        return None


def format_size(bytes_size: int) -> str:
    """将字节转换为人类可读格式"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_size < 1024:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024
    return f"{bytes_size:.2f} PB"


def main():
    parser = argparse.ArgumentParser(description="获取 HuggingFace 数据集元信息")
    parser.add_argument("--dataset", "-d", required=True, help="数据集名称，如 'HuggingFaceFW/fineweb'")
    parser.add_argument("--output", "-o", default=".", help="输出目录")
    args = parser.parse_args()

    output_path = Path(args.output)
    output_path.mkdir(parents=True, exist_ok=True)

    print(f"Fetching info for: {args.dataset}")
    info = get_dataset_info(args.dataset)

    if info:
        print(f"\n✓ Found: {info.get('id', 'N/A')}")
        print(f"  Author: {info.get('author', 'N/A')}")
        print(f"  License: {info.get('cardData', {}).get('license', 'N/A')}")
        print(f"  Downloads: {info.get('downloads', 0):,}")
        print(f"  Likes: {info.get('likes', 0)}")
        
        # 存储大小
        storage = info.get('usedStorage')
        if storage:
            print(f"  Storage: {format_size(storage)}")

        # Dataset Info
        ds_info = info.get('cardData', {}).get('dataset_info', {})
        if ds_info:
            splits = ds_info.get('splits', [])
            for split in splits:
                name = split.get('name', 'N/A')
                num_ex = split.get('num_examples', 'N/A')
                print(f"  {name} samples: {num_ex:,}" if isinstance(num_ex, int) else f"  {name} samples: {num_ex}")

        # 保存完整元信息到缓存
        cache_file = output_path / f"{args.dataset.replace('/', '--')}_meta.json"
        with open(cache_file, 'w', encoding='utf-8') as f:
            json.dump(info, f, indent=2, ensure_ascii=False)
        print(f"\n✓ Metadata saved to: {cache_file}")
    else:
        print("✗ Failed to fetch dataset info")
        sys.exit(1)


if __name__ == "__main__":
    main()
