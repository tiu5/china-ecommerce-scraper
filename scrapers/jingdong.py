#!/usr/bin/env python3
"""
京东评论采集器

功能：从京东平台获取商品评论数据
"""

import requests
import json
import time
import random
from datetime import datetime

class JingdongScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "zh-CN,zh;q=0.9",
            "Connection": "keep-alive"
        }
        self.session = requests.Session()
    
    def get_comments(self, product_id, page=1, page_size=10):
        """
        获取京东商品评论
        
        Args:
            product_id: 商品ID
            page: 页码
            page_size: 每页评论数
            
        Returns:
            评论数据列表
        """
        try:
            # 京东评论API URL（模拟，实际需要根据京东API格式调整）
            url = f"https://club.jd.com/comment/productPageComments.action"
            params = {
                "productId": product_id,
                "score": 0,  # 0: 全部, 1: 差评, 2: 中评, 3: 好评
                "sortType": 5,  # 5: 最新
                "page": page - 1,  # 京东API从0开始
                "pageSize": page_size,
                "isShadowSku": 0,
                "rid": 0,
                "fold": 1
            }
            
            # 添加随机延迟，避免被反爬
            time.sleep(random.uniform(1, 3))
            
            response = self.session.get(url, headers=self.headers, params=params)
            
            if response.status_code == 200:
                data = response.json()
                
                # 提取评论数据
                comments = []
                if 'comments' in data:
                    for item in data['comments']:
                        comment = {
                            "productId": product_id,
                            "content": item.get('content', ''),
                            "score": item.get('score', 0),
                            "creationTime": item.get('creationTime', ''),
                            "nickname": item.get('nickname', ''),
                            "images": item.get('images', []),
                            "videos": item.get('videos', []),
                            "afterUserComment": item.get('afterUserComment', {}),
                            "reply": item.get('reply', {})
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
        page_size = 10
        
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
    
    parser = argparse.ArgumentParser(description="京东评论采集器")
    parser.add_argument("--product-id", type=str, required=True, help="商品ID")
    parser.add_argument("--max-count", type=int, default=100, help="最大采集数量")
    parser.add_argument("--output", type=str, default="jingdong_comments.json", help="输出文件路径")
    
    args = parser.parse_args()
    
    scraper = JingdongScraper()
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
    print("京东评论采集器")
    print("=" * 50)
    main()
