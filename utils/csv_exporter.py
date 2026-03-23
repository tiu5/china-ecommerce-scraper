#!/usr/bin/env python3
"""
CSV导出工具

功能：将转换后的数据导出为标准CSV格式
"""

import json
import csv
import argparse
from datetime import datetime

def export_to_csv(data_file, output_file):
    """
    将数据导出为CSV格式
    
    Args:
        data_file: 包含转换后数据的JSON文件
        output_file: 输出CSV文件路径
    """
    # 读取数据
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        print(f"读取数据文件失败: {e}")
        return False
    
    if not data:
        print("数据为空")
        return False
    
    # 定义CSV列名
    fieldnames = [
        "product_id", "title", "content", "rating", "date",
        "user", "image_count", "video_count", "follow_up", "reply"
    ]
    
    # 导出为CSV
    try:
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for item in data:
                # 确保所有字段都存在
                row = {}
                for field in fieldnames:
                    row[field] = item.get(field, "")
                writer.writerow(row)
        
        print(f"✓ 导出完成：{len(data)} 条评论")
        print(f"  输入：{data_file}")
        print(f"  输出：{output_file}")
        return True
    except Exception as e:
        print(f"导出CSV失败: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="CSV导出工具")
    parser.add_argument("--data", type=str, required=True, help="数据JSON文件路径")
    parser.add_argument("--output", type=str, required=True, help="输出CSV文件路径")
    
    args = parser.parse_args()
    
    export_to_csv(args.data, args.output)

if __name__ == "__main__":
    print("=" * 50)
    print("CSV导出工具")
    print("=" * 50)
    main()
