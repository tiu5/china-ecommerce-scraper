#!/usr/bin/env python3
"""
国内电商平台数据转换工具

功能：将各平台的原始评论数据转换为标准格式
支持平台：淘宝、京东、拼多多
"""

import json
import csv
import sys
import argparse
from datetime import datetime

class DataTransformer:
    def __init__(self):
        pass
    
    def transform_taobao(self, raw_data):
        """
        转换淘宝评论数据为标准格式
        
        淘宝原始数据结构：
        {
            "rateContent": "评论内容",
            "rateDate": "2023-01-01 12:00:00",
            "userNick": "用户昵称",
            "auctionSku": "商品规格",
            "rateId": "评论ID",
            "star": 5,
            "pics": ["图片URL1", "图片URL2"],
            "videos": ["视频URL1"],
            "appendComment": {
                "content": "追评内容",
                "time": "2023-01-02 12:00:00"
            },
            "reply": "商家回复内容"
        }
        """
        transformed_data = []
        
        for item in raw_data:
            review = {
                "product_id": item.get("productId", ""),
                "title": item.get("rateContent", "")[:50],  # 使用评论内容前50字符作为标题
                "content": item.get("rateContent", ""),
                "rating": item.get("star", 0),
                "date": item.get("rateDate", ""),
                "user": item.get("userNick", ""),
                "image_count": len(item.get("pics", [])),
                "video_count": len(item.get("videos", [])),
                "follow_up": item.get("appendComment", {}).get("content", ""),
                "reply": item.get("reply", "")
            }
            transformed_data.append(review)
        
        return transformed_data
    
    def transform_jingdong(self, raw_data):
        """
        转换京东评论数据为标准格式
        
        京东原始数据结构：
        {
            "id": "评论ID",
            "content": "评论内容",
            "score": 5,
            "creationTime": "2023-01-01 12:00:00",
            "nickname": "用户昵称",
            "userImage": "用户头像",
            "images": ["图片URL1"],
            "videos": ["视频URL1"],
            "afterUserComment": {
                "content": "追评内容",
                "commentTime": "2023-01-02 12:00:00"
            },
            "reply": {
                "content": "商家回复内容"
            }
        }
        """
        transformed_data = []
        
        for item in raw_data:
            review = {
                "product_id": item.get("productId", ""),
                "title": item.get("content", "")[:50],  # 使用评论内容前50字符作为标题
                "content": item.get("content", ""),
                "rating": item.get("score", 0),
                "date": item.get("creationTime", ""),
                "user": item.get("nickname", ""),
                "image_count": len(item.get("images", [])),
                "video_count": len(item.get("videos", [])),
                "follow_up": item.get("afterUserComment", {}).get("content", ""),
                "reply": item.get("reply", {}).get("content", "")
            }
            transformed_data.append(review)
        
        return transformed_data
    
    def transform_pdd(self, raw_data):
        """
        转换拼多多评论数据为标准格式
        
        拼多多原始数据结构：
        {
            "comment": "评论内容",
            "comment_time": "2023-01-01 12:00:00",
            "user_name": "用户昵称",
            "rating": 5,
            "image_list": ["图片URL1"],
            "video_list": ["视频URL1"],
            "reply": "商家回复内容",
            "append_comment": "追评内容"
        }
        """
        transformed_data = []
        
        for item in raw_data:
            review = {
                "product_id": item.get("product_id", ""),
                "title": item.get("comment", "")[:50],  # 使用评论内容前50字符作为标题
                "content": item.get("comment", ""),
                "rating": item.get("rating", 0),
                "date": item.get("comment_time", ""),
                "user": item.get("user_name", ""),
                "image_count": len(item.get("image_list", [])),
                "video_count": len(item.get("video_list", [])),
                "follow_up": item.get("append_comment", ""),
                "reply": item.get("reply", "")
            }
            transformed_data.append(review)
        
        return transformed_data
    
    def transform(self, platform, raw_data):
        """
        根据平台选择转换方法
        """
        if platform == "taobao":
            return self.transform_taobao(raw_data)
        elif platform == "jingdong":
            return self.transform_jingdong(raw_data)
        elif platform == "pdd":
            return self.transform_pdd(raw_data)
        else:
            raise ValueError(f"不支持的平台: {platform}")

def main():
    parser = argparse.ArgumentParser(description="国内电商平台数据转换工具")
    parser.add_argument("--platform", type=str, required=True, choices=["taobao", "jingdong", "pdd"],
                        help="电商平台")
    parser.add_argument("--input", type=str, required=True, help="输入JSON文件路径")
    parser.add_argument("--output", type=str, required=True, help="输出CSV文件路径")
    
    args = parser.parse_args()
    
    # 读取原始数据
    try:
        with open(args.input, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
    except Exception as e:
        print(f"读取输入文件失败: {e}")
        return
    
    # 转换数据
    transformer = DataTransformer()
    try:
        transformed_data = transformer.transform(args.platform, raw_data)
    except Exception as e:
        print(f"数据转换失败: {e}")
        return
    
    # 导出为CSV
    if transformed_data:
        # 定义CSV列名
        fieldnames = [
            "product_id", "title", "content", "rating", "date",
            "user", "image_count", "video_count", "follow_up", "reply"
        ]
        
        try:
            with open(args.output, 'w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                for item in transformed_data:
                    writer.writerow(item)
            print(f"✓ 转换完成：{len(transformed_data)} 条评论")
            print(f"  输入：{args.input}")
            print(f"  输出：{args.output}")
        except Exception as e:
            print(f"导出CSV失败: {e}")
    else:
        print("转换后的数据为空")

if __name__ == "__main__":
    print("=" * 50)
    print("国内电商平台数据转换工具")
    print("=" * 50)
    main()
