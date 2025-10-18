import pandas as pd
import re
from typing import List, Tuple, Optional

class DLotteryChecker:
    def __init__(self, data_file):
        """
        初始化检查器
        :param data_file: 包含大乐透历史数据的Excel文件路径
        """
        self.data_file = data_file
        self.df = None
        self.history_draws = set()  # 存储所有历史开奖号码
        
    def load_data(self):
        """加载Excel数据文件"""
        try:
            self.df = pd.read_excel(self.data_file)
            print(f"成功加载历史数据，共 {len(self.df)} 条记录")
            return True
        except Exception as e:
            print(f"加载数据失败: {e}")
            return False
    
    def process_history_data(self):
        """处理历史数据，提取所有开奖号码"""
        if self.df is None:
            print("请先加载数据")
            return False
        
        for _, row in self.df.iterrows():
            front_str = str(row.get('前区', ''))
            back_str = str(row.get('后区', ''))
            
            if front_str and front_str != 'nan' and back_str and back_str != 'nan':
                # 标准化号码格式：去除可能的空格差异，统一为两位数
                front_nums = [f"{int(num):02d}" for num in front_str.split()]
                back_nums = [f"{int(num):02d}" for num in back_str.split()]
                
                # 创建唯一标识符：前区排序后连接 + | + 后区排序后连接
                front_key = " ".join(sorted(front_nums))
                back_key = " ".join(sorted(back_nums))
                draw_key = f"{front_key}|{back_key}"

                if draw_key in self.history_draws:
                    print(f"{draw_key} 存在于Set中")
                
                self.history_draws.add(draw_key)
        
        print(f"已处理 {len(self.history_draws)} 组历史开奖号码")
        return True
    
    def parse_input_numbers(self, input_str: str) -> Optional[Tuple[List[str], List[str]]]:
        """
        解析用户输入的号码
        支持多种格式：空格分隔、逗号分隔、中文分隔等
        """
        # 移除所有非数字字符（保留空格和逗号）
        cleaned = re.sub(r'[^\d\s,，前区后区]', '', input_str)
        
        # 尝试提取前区和后区
        if '前区' in cleaned and '后区' in cleaned:
            # 格式：前区xx xx xx xx xx 后区xx xx
            parts = re.split(r'前区|后区', cleaned)
            if len(parts) >= 3:
                front_part = parts[1].strip()
                back_part = parts[2].strip()
            else:
                return None
        else:
            # 格式：xx xx xx xx xx + xx xx 或类似
            if '+' in cleaned:
                parts = cleaned.split('+')
                if len(parts) == 2:
                    front_part, back_part = parts
                else:
                    return None
            else:
                # 尝试按空格分割，取前5个和后2个
                all_nums = re.findall(r'\d+', cleaned)
                if len(all_nums) == 7:
                    front_part = " ".join(all_nums[:5])
                    back_part = " ".join(all_nums[5:])
                else:
                    return None
        
        # 提取数字并格式化为两位数
        try:
            front_nums = [f"{int(num):02d}" for num in re.findall(r'\d+', front_part)]
            back_nums = [f"{int(num):02d}" for num in re.findall(r'\d+', back_part)]
            
            if len(front_nums) != 5 or len(back_nums) != 2:
                return None
                
            return front_nums, back_nums
        except ValueError:
            return None
    
    def check_numbers(self, front_nums: List[str], back_nums: List[str]) -> bool:
        """检查号码是否在历史开奖号码中出现过"""
        # 创建标准化键
        front_key = " ".join(sorted(front_nums))
        back_key = " ".join(sorted(back_nums))
        draw_key = f"{front_key}|{back_key}"
        
        return draw_key in self.history_draws
    
    def find_matching_draw(self, front_nums: List[str], back_nums: List[str]) -> Optional[dict]:
        """查找匹配的历史开奖记录"""
        if self.df is None:
            return None
            
        front_key = " ".join(sorted(front_nums))
        back_key = " ".join(sorted(back_nums))
        
        for _, row in self.df.iterrows():
            row_front = " ".join(sorted([f"{int(num):02d}" for num in str(row.get('前区', '')).split()]))
            row_back = " ".join(sorted([f"{int(num):02d}" for num in str(row.get('后区', '')).split()]))
            
            if row_front == front_key and row_back == back_key:
                return {
                    '期号': row.get('期号', '未知'),
                    '开奖日期': row.get('开奖日期', '未知'),
                    '前区': row.get('前区', ''),
                    '后区': row.get('后区', '')
                }
        
        return None
    
    def run_checker(self):
        """运行号码检查器"""
        print("大乐透中奖号码检查器")
        print("=" * 50)
        
        # 加载数据
        if not self.load_data():
            return
        
        # 处理历史数据
        if not self.process_history_data():
            return
        
        while True:
            print("\n请输入您要检查的大乐透号码（输入'退出'结束程序）:")
            print("支持格式:")
            print("1. 前区01 12 18 24 31 后区03 08")
            print("2. 01 12 18 24 31 + 03 08")
            print("3. 01,12,18,24,31,03,08")
            
            user_input = input("请输入: ").strip()
            
            if user_input.lower() in ['退出', 'exit', 'quit']:
                print("感谢使用，再见！")
                break
            
            # 解析输入
            parsed = self.parse_input_numbers(user_input)
            if not parsed:
                print("输入格式不正确，请重新输入")
                continue
            
            front_nums, back_nums = parsed
            
            # 检查号码是否有效
            front_valid = all(1 <= int(num) <= 35 for num in front_nums)
            back_valid = all(1 <= int(num) <= 12 for num in back_nums)
            
            if not front_valid:
                print("前区号码应在1-35范围内")
                continue
                
            if not back_valid:
                print("后区号码应在1-12范围内")
                continue
            
            # 检查重复号码
            if len(set(front_nums)) != 5:
                print("前区号码不能重复")
                continue
                
            if len(set(back_nums)) != 2:
                print("后区号码不能重复")
                continue
            
            print(f"\n您输入的号码: 前区 {' '.join(front_nums)} | 后区 {' '.join(back_nums)}")
            
            # 检查是否中过奖
            is_winner = self.check_numbers(front_nums, back_nums)
            
            if is_winner:
                print("⚠️  这个号码曾经中过奖！")
                # 查找匹配的历史记录
                match = self.find_matching_draw(front_nums, back_nums)
                if match:
                    print(f"中奖号码: 前区 {match.get('前区', '')} | 后区 {match.get('后区', '')}")
            else:
                print("✅ 这个号码未曾中过奖")
            
            # 提供继续检查的选项
            continue_check = input("\n是否继续检查其他号码? (y/n): ").lower()
            if continue_check not in ['y', 'yes', '是']:
                print("感谢使用，再见！")
                break

def main():
    # 获取数据文件路径
    data_file = input("请输入大乐透历史数据文件路径 (默认: number.xlsx): ") or "number.xlsx"
    
    # 创建检查器并运行
    checker = DLotteryChecker(data_file)
    checker.run_checker()

if __name__ == "__main__":
    main()