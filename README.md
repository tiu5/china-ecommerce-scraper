# China E-commerce Scraper

国内电商平台评论数据采集工具，支持从淘宝、京东、拼多多等平台获取评论数据，并转换为标准格式。

## 功能特性

- **多平台支持**：淘宝/天猫、京东、拼多多
- **标准输出格式**：统一的CSV格式，便于后续分析
- **数据完整性**：包含评论内容、评分、时间、用户信息等
- **反爬处理**：内置随机延迟，避免被平台封禁
- **批量采集**：支持指定采集数量

## 目录结构

```
china-ecommerce-scraper/
├── skill.md              # Skill 定义文件
├── README.md             # 本说明文件
├── scrapers/             # 平台采集脚本
│   ├── taobao.py         # 淘宝采集器
│   ├── jingdong.py       # 京东采集器
│   └── pdd.py            # 拼多多采集器
├── utils/                # 工具脚本
│   ├── data_transformer.py  # 数据转换工具
│   └── csv_exporter.py   # CSV导出工具
└── scraped_data/         # 采集结果输出目录
    └── {平台}_{商品ID}_{日期}/
        └── reviews.csv
```

## 快速开始

### 在 OpenClaw 中使用

1. **调用技能**：
   ```
   请从淘宝采集商品评论：1234567890
   ```

2. **参数收集**：系统会自动询问：
   - 电商平台（淘宝/京东/拼多多）
   - 商品ID
   - 采集数量（100/300/500）

3. **执行采集**：系统会自动执行采集并转换为标准格式

4. **查看结果**：采集结果会保存在 `scraped_data/` 目录

### 手动使用脚本

#### 1. 采集评论

**淘宝**：
```bash
python3 .claude/skills/china-ecommerce-scraper/scrapers/taobao.py \
    --product-id 1234567890 \
    --max-count 100 \
    --output taobao_comments.json
```

**京东**：
```bash
python3 .claude/skills/china-ecommerce-scraper/scrapers/jingdong.py \
    --product-id 1234567890 \
    --max-count 100 \
    --output jingdong_comments.json
```

**拼多多**：
```bash
python3 .claude/skills/china-ecommerce-scraper/scrapers/pdd.py \
    --product-id 1234567890 \
    --max-count 100 \
    --output pdd_comments.json
```

#### 2. 转换数据

```bash
python3 .claude/skills/china-ecommerce-scraper/utils/data_transformer.py \
    --platform taobao \
    --input taobao_comments.json \
    --output reviews.csv
```

#### 3. 导出CSV

```bash
python3 .claude/skills/china-ecommerce-scraper/utils/csv_exporter.py \
    --data transformed_data.json \
    --output reviews.csv
```

## 输出格式

生成的CSV文件包含以下列：

| 列名 | 描述 |
|------|------|
| `product_id` | 商品ID |
| `title` | 评论标题（使用评论内容前50字符） |
| `content` | 评论内容 |
| `rating` | 评分（1-5星） |
| `date` | 评论时间 |
| `user` | 用户昵称 |
| `image_count` | 图片数量 |
| `video_count` | 视频数量 |
| `follow_up` | 追评内容 |
| `reply` | 商家回复内容 |

## 注意事项

1. **采集合规性**：请遵守各平台的使用条款，合理采集数据
2. **反爬措施**：脚本已内置随机延迟，但仍建议控制采集频率
3. **数据量**：单次采集建议不超过500条评论
4. **网络连接**：需要稳定的网络连接以确保采集成功率
5. **API变化**：各平台API可能会更新，需要定期维护脚本

## 故障排除

### 常见问题

1. **请求失败**：可能是网络问题或被平台限制，建议增加延迟时间
2. **数据为空**：可能是商品ID错误或商品没有评论
3. **格式错误**：可能是平台API返回格式变化，需要更新脚本

### 解决方案

- 检查商品ID是否正确
- 确保网络连接正常
- 适当增加延迟时间
- 检查平台API是否有变化

## 技术说明

### 采集原理

- **淘宝**：使用淘宝评论API，处理JSONP响应
- **京东**：使用京东评论API，直接获取JSON数据
- **拼多多**：使用拼多多评论API，处理嵌套JSON结构

### 数据处理

1. **原始数据采集**：从各平台API获取原始评论数据
2. **数据清洗**：处理空值、异常数据和重复数据
3. **格式转换**：将各平台数据转换为统一格式
4. **CSV导出**：生成标准CSV文件

## 扩展建议

1. **增加更多平台**：如苏宁、国美等
2. **添加代理支持**：使用代理IP避免被封禁
3. **增加数据过滤**：支持按关键词、时间等筛选评论
4. **添加自动更新**：定期自动采集评论数据
5. **集成分析工具**：与评论分析工具直接对接

## License

MIT
