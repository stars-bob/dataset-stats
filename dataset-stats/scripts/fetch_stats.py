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

def run_huggingface_cli(args: list) -> tuple[int, str, str]:
    """运行 huggingface-cli 命令"""
    cmd = ["huggingface-cli"] + args
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr

def get_dataset_info(dataset_name: str) -> Optional[dict]:
    """获取数据集元信息"""
    from huggingface_hub import dataset_info, hf_hub_download
    import requests
    
    try:
        info = dataset_info(dataset_name)
        return {
            "id": info.id,
            "author": info.author,
            "sha": info.sha,
            "created_at": str(info.created_at) if info.created_at else None,
            "last_modified": str(info.last_modified) if info.last_modified else None,
            "private": info.private,
            "gated": info.gated,
            "disabled": info.disabled,
            "downloads": info.downloads,
            "likes": info.likes,
            "tags": info.tags,
            "card": info.card_data if hasattr(info, 'card_data') else None,
        }
    except Exception as e:
        print(f"Error fetching info for {dataset_name}: {e}")
        return None

def download_readme(dataset_name: str, cache_dir: str) -> Optional[str]:
    """下载README文件到缓存"""
    from huggingface_hub import hf_hub_download
    
    try:
        readme_path = hf_hub_download(
            repo_id=dataset_name,
            filename="README.md",
            repo_type="dataset",
            cache_dir=cache_dir,
            local_dir=os.path.join(cache_dir, dataset_name.replace("/", "--")),
            local_dir_use_symlinks=False
        )
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"README not found or error: {e}")
        return None

def main():
    parser = argparse.ArgumentParser(description="获取HuggingFace数据集元信息")
    parser.add_argument("--dataset", "-d", required=True, help="数据集名称，如 'HuggingFaceFW/fineweb'")
    parser.add_argument("--cache", "-c", default="cache", help="缓存目录")
    parser.add_argument("--output", "-o", default="datasets", help="输出目录")
    args = parser.parse_args()
    
    cache_path = Path(args.cache)
    cache_path.mkdir(parents=True, exist_ok=True)
    
    output_path = Path(args.output)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print(f"Fetching info for: {args.dataset}")
    info = get_dataset_info(args.dataset)
    
    if info:
        print(f"Found: {info['id']}")
        print(f"Downloads: {info['downloads']:,}")
        print(f"Likes: {info['likes']}")
        
        # 下载README
        readme = download_readme(args.dataset, str(cache_path))
        if readme:
            readme_cache = cache_path / f"{args.dataset.replace('/', '--')}_README.md"
            readme_cache.write_text(readme, encoding='utf-8')
            print(f"README saved to: {readme_cache}")
        
        # 保存元信息
        meta_file = output_path / f"{args.dataset.replace('/', '--')}_meta.json"
        with open(meta_file, 'w', encoding='utf-8') as f:
            json.dump(info, f, indent=2, ensure_ascii=False)
        print(f"Metadata saved to: {meta_file}")
    else:
        print("Failed to fetch dataset info")
        sys.exit(1)

if __name__ == "__main__":
    main()
