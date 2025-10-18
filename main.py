import requests
import pandas as pd
import time

class DLotteryCrawler:
    def __init__(self):
        self.base_url = "https://webapi.sporttery.cn/gateway/lottery/getHistoryPageListV1.qry"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
            'Accept': 'application/json, text/javascript, */*; q=0.01',
            'Accept-Language': 'zh-CN,zh;q=0.9',
            'Accept-Encoding': 'gzip, deflate, br, zstd',
            'Referer': 'https://static.sporttery.cn/',
        }
        self.lottery_data = []
    
    def crawl_page(self, page_no):
        """爬取单页数据"""
        params = {
            'gameNo': 85,
            'provinceId': 0,
            'pageSize': 30,
            'isVerify': 1,
            'pageNo': page_no
        }
        
        try:
            response = requests.get(
                self.base_url, 
                params=params, 
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()
            return response.json()
        except:
            return None
    
    def parse_data(self, data):
        """解析数据，只保留中奖号码"""
        draws = []
        
        if not data or 'value' not in data or 'list' not in data['value']:
            return draws
        
        for item in data['value']['list']:
            try:
                # 提取号码
                if 'lotteryDrawResult' in item:
                    numbers = item['lotteryDrawResult'].split()
                    front_numbers = numbers[:5]  # 前区5个号码
                    back_numbers = numbers[5:7]  # 后区2个号码
                    
                    # 只保留号码信息
                    draw_info = {
                        '期号': item.get('lotteryDrawNum', ''),
                        '开奖日期': item.get('lotteryDrawTime', ''),
                        '前区': ' '.join(front_numbers),
                        '后区': ' '.join(back_numbers)
                    }
                    draws.append(draw_info)
            except:
                continue
        
        return draws
    
    def crawl_until_empty(self):
        """爬取所有数据，直到没有数据返回"""
        print("开始爬取大乐透中奖号码...")
        page_no = 1
        empty_count = 0  # 记录连续空页次数
        
        while empty_count < 3:  # 连续3页没有数据则停止
            print(f"正在爬取第 {page_no} 页...")
            
            data = self.crawl_page(page_no)
            if not data:
                print(f"第 {page_no} 页请求失败")
                empty_count += 1
                page_no += 1
                continue
            
            draws = self.parse_data(data)
            if not draws:
                print(f"第 {page_no} 页无有效数据")
                empty_count += 1
            else:
                empty_count = 0  # 重置计数器
                self.lottery_data.extend(draws)
                print(f"第 {page_no} 页获取到 {len(draws)} 组号码")
            
            page_no += 1
            time.sleep(0.5)  # 添加延迟避免请求过于频繁
        
        print(f"爬取完成，共获取 {len(self.lottery_data)} 组中奖号码")
        return len(self.lottery_data)
    
    def save_to_excel(self, filename='number.xlsx'):
        """保存数据到Excel文件"""
        if not self.lottery_data:
            print("没有数据可保存")
            return False
        
        df = pd.DataFrame(self.lottery_data)
        df.to_excel(filename, index=False)
        print(f"数据已保存到 {filename}")
        return True

# 使用示例
if __name__ == "__main__":
    # 创建爬虫实例
    crawler = DLotteryCrawler()
    
    # 爬取数据，直到没有数据返回
    crawler.crawl_until_empty()
    
    # 保存数据到Excel文件
    crawler.save_to_excel('number.xlsx')
    
    # 显示前几条数据
    if crawler.lottery_data:
        print("\n前5组中奖号码:")
        for i, draw in enumerate(crawler.lottery_data[:5]):
            print(f"{i+1}. 前区: {draw['前区']} | 后区: {draw['后区']}")