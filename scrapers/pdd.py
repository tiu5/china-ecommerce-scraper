#!/usr/bin/env python3
"""
拼多多评论采集器

功能：从拼多多平台获取商品评论数据
"""

import requests
import json
import time
import random
from datetime import datetime

class PddScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Connection": "keep-alive"
        }
        self.session = requests.Session()
    
    def get_comments(self, product_id, page=1, page_size=20):
        """
        获取拼多多商品评论
        
        Args:
            product_id: 商品ID
            page: 页码
            page_size: 每页评论数
            
        Returns:
            评论数据列表
        """
        try:
            # 拼多多评论API URL（模拟，实际需要根据拼多多API格式调整）
            url = f"https://mobile.yangkeduo.com/proxy/api/api/comment/list"
            params = {
                "goods_id": product_id,
                "page": page,
                "size": page_size,
                "with_picture": 0,  # 0: 全部, 1: 有图
                "with_video": 0,  # 0: 全部, 1: 有视频
                "comment_type": 0,  # 0: 全部, 1: 好评, 2: 中评, 3: 差评
                "sort_type": 1  # 1: 最新, 2: 最热
            }
            
            # 添加随机延迟，避免被反爬
            time.sleep(random.uniform(1, 3))
            
            response = self.session.get(url, headers=self.headers, params=params)
            
            if response.status_code == 200:
                data = response.json()
                
                # 提取评论数据
                comments = []
                if 'data' in data and 'comments' in data['data']:
                    for item in data['data']['comments']:
                        comment = {
                            "product_id": product_id,
                            "comment": item.get('content', ''),
                            "comment_time": item.get('create_time', ''),
                            "user_name": item.get('user', {}).get('name', ''),
                            "rating": item.get('rating', 0),
                            "image_list": item.get('image_list', []),
                            "video_list": item.get('video_list', []),
                            "reply": item.get('reply', ''),
                            "append_comment": item.get('append_comment', {}).get('content', '')
                        }
                        comments.append(comment)
                return comments
            else:
                print(f"请求失败: {response.status_code}")
                return []
        except Exception as e:
            print(f"获取评论失败: {e}")
            return []
    
    def scrape(self, product_id, max_count=100):
        """
        批量采集评论
        
        Args:
            product_id: 商品ID
            max_count: 最大采集数量
            
        Returns:
            评论数据列表
        """
        all_comments = []
        page = 1
        page_size = 20
        
        while len(all_comments) < max_count:
            comments = self.get_comments(product_id, page, page_size)
            
            if not comments:
                break
            
            all_comments.extend(comments)
            
            # 限制采集数量
            if len(all_comments) >= max_count:
                all_comments = all_comments[:max_count]
                break
            
            page += 1
            
            # 添加额外延迟，避免被反爬
            time.sleep(random.uniform(2, 4))
        
        print(f"✓ 采集完成：{len(all_comments)} 条评论")
        return all_comments

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="拼多多评论采集器")
    parser.add_argument("--product-id", type=str, required=True, help="商品ID")
    parser.add_argument("--max-count", type=int, default=100, help="最大采集数量")
    parser.add_argument("--output", type=str, default="pdd_comments.json", help="输出文件路径")
    
    args = parser.parse_args()
    
    scraper = PddScraper()
    comments = scraper.scrape(args.product_id, args.max_count)
    
    # 保存结果
    if comments:
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(comments, f, ensure_ascii=False, indent=2)
        print(f"✓ 数据已保存到：{args.output}")
    else:
        print("未采集到评论数据")

if __name__ == "__main__":
    print("=" * 50)
    print("拼多多评论采集器")
    print("=" * 50)
    main()
