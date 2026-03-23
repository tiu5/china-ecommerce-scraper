#!/usr/bin/env python3
"""
淘宝评论采集器

功能：从淘宝平台获取商品评论数据
"""

import requests
import json
import time
import random
from datetime import datetime

class TaobaoScraper:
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
        获取淘宝商品评论
        
        Args:
            product_id: 商品ID
            page: 页码
            page_size: 每页评论数
            
        Returns:
            评论数据列表
        """
        try:
            # 淘宝评论API URL（模拟，实际需要根据淘宝API格式调整）
            url = f"https://rate.taobao.com/feedRateList.htm"
            params = {
                "auctionNumId": product_id,
                "page": page,
                "pageSize": page_size,
                "currentPageNum": page,
                "rateType": "0",  # 0: 全部, 1: 好评, 2: 中评, 3: 差评
                "orderType": "3",  # 3: 最新
                "callback": "jsonp_callback"
            }
            
            # 添加随机延迟，避免被反爬
            time.sleep(random.uniform(1, 3))
            
            response = self.session.get(url, headers=self.headers, params=params)
            
            if response.status_code == 200:
                # 处理JSONP响应
                content = response.text
                if content.startswith('jsonp_callback(') and content.endswith(')'):
                    json_content = content[17:-1]
                    data = json.loads(json_content)
                    
                    # 提取评论数据
                    comments = []
                    if 'comments' in data:
                        for item in data['comments']:
                            comment = {
                                "productId": product_id,
                                "rateContent": item.get('content', ''),
                                "rateDate": item.get('date', ''),
                                "userNick": item.get('user', {}).get('nick', ''),
                                "star": item.get('star', 0),
                                "pics": item.get('pics', []),
                                "videos": item.get('videos', []),
                                "appendComment": item.get('appendComment', {}),
                                "reply": item.get('reply', '')
                            }
                            comments.append(comment)
                    return comments
                else:
                    print("响应格式错误")
                    return []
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
    
    parser = argparse.ArgumentParser(description="淘宝评论采集器")
    parser.add_argument("--product-id", type=str, required=True, help="商品ID")
    parser.add_argument("--max-count", type=int, default=100, help="最大采集数量")
    parser.add_argument("--output", type=str, default="taobao_comments.json", help="输出文件路径")
    
    args = parser.parse_args()
    
    scraper = TaobaoScraper()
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
    print("淘宝评论采集器")
    print("=" * 50)
    main()
