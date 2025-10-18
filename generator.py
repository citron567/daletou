import random
import pandas as pd
import os
from typing import List, Dict, Set, Tuple

class DLotteryGenerator:
    def __init__(self, history_file=None):
        # 大乐透规则：前区1-35选5，后区1-12选2
        self.front_range = list(range(1, 36))  # 前区号码范围：1-35
        self.back_range = list(range(1, 13))   # 后区号码范围：1-12
        self.front_count = 5  # 前区选择数量
        self.back_count = 2   # 后区选择数量
        
        # 加载历史号码数据
        self.history_draws = set()
        if history_file and os.path.exists(history_file):
            self.load_history_draws(history_file)
    
    def load_history_draws(self, filename: str):
        """从Excel文件加载历史号码数据"""
        try:
            df = pd.read_excel(filename)
            for _, row in df.iterrows():
                # 将前区和后区号码组合成字符串作为唯一标识
                front = row.get('前区', '')
                back = row.get('后区', '')
                if pd.notna(front) and pd.notna(back):
                    self.history_draws.add(f"{front}|{back}")
            print(f"已加载 {len(self.history_draws)} 组历史号码")
        except Exception as e:
            print(f"加载历史数据失败: {e}")
    
    def generate_single_draw(self) -> Dict[str, str]:
        """生成单组大乐透号码"""
        # 随机选择前区号码并排序
        front_numbers = sorted(random.sample(self.front_range, self.front_count))
        
        # 随机选择后区号码并排序
        back_numbers = sorted(random.sample(self.back_range, self.back_count))
        
        return {
            "前区": " ".join(f"{num:02d}" for num in front_numbers),
            "后区": " ".join(f"{num:02d}" for num in back_numbers)
        }
    
    def is_duplicate(self, draw: Dict[str, str]) -> bool:
        """检查号码是否在历史数据中存在"""
        key = f"{draw['前区']}|{draw['后区']}"
        return key in self.history_draws
    
    def generate_unique_draws(self, count: int = 5, max_attempts: int = 1000) -> List[Dict[str, str]]:
        """生成多组不重复的大乐透号码"""
        draws = []
        attempts = 0
        
        while len(draws) < count and attempts < max_attempts:
            new_draw = self.generate_single_draw()
            if not self.is_duplicate(new_draw):
                draws.append(new_draw)
            attempts += 1
        
        if attempts >= max_attempts and len(draws) < count:
            print(f"警告: 在 {max_attempts} 次尝试后，只生成了 {len(draws)} 组唯一号码")
        
        return draws
    
    def display_draws(self, draws: List[Dict[str, str]]):
        """显示生成的号码"""
        print("\n生成的大乐透号码:")
        print("-" * 40)
        for i, draw in enumerate(draws, 1):
            is_dup = " (历史已存在)" if self.is_duplicate(draw) else " (全新)"
            print(f"第{i:2d}组: 前区 {draw['前区']} | 后区 {draw['后区']}{is_dup}")

def main():
    # 询问是否有历史数据文件
    history_file = input("请输入历史数据Excel文件路径 (直接回车跳过): ").strip()
    
    # 创建生成器实例
    generator = DLotteryGenerator(history_file if history_file else None)
    
    # 询问用户要生成多少组号码
    try:
        count = int(input("请输入要生成的大乐透号码组数 (默认5组): ") or 5)
        if count <= 0:
            print("组数必须大于0，使用默认值5")
            count = 5
    except ValueError:
        print("输入无效，使用默认值5")
        count = 5
    
    # 生成号码
    if generator.history_draws:
        draws = generator.generate_unique_draws(count)
    else:
        draws = generator.generate_unique_draws(count)
    
    # 显示生成的号码
    generator.display_draws(draws)
    
    print("\n祝您好运！")

if __name__ == "__main__":
    main()