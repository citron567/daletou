import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import os

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

class DLotteryAnalyzer:
    def __init__(self, data_file):
        """
        初始化分析器
        :param data_file: 包含大乐透历史数据的Excel文件路径
        """
        self.data_file = data_file
        self.df = None
        self.front_numbers = []  # 所有前区号码
        self.back_numbers = []   # 所有后区号码
        self.front_freq = None   # 前区号码频率
        self.back_freq = None    # 后区号码频率
        
    def load_data(self):
        """加载Excel数据文件"""
        try:
            self.df = pd.read_excel(self.data_file)
            print(f"成功加载数据，共 {len(self.df)} 条记录")
            return True
        except Exception as e:
            print(f"加载数据失败: {e}")
            return False
    
    def extract_numbers(self):
        """从数据中提取前后区号码"""
        if self.df is None:
            print("请先加载数据")
            return False
        
        # 提取前区号码
        for _, row in self.df.iterrows():
            front_str = str(row.get('前区', ''))
            if front_str and front_str != 'nan':
                # 分割字符串并转换为整数
                numbers = [int(num) for num in front_str.split()]
                self.front_numbers.extend(numbers)
        
        # 提取后区号码
        for _, row in self.df.iterrows():
            back_str = str(row.get('后区', ''))
            if back_str and back_str != 'nan':
                # 分割字符串并转换为整数
                numbers = [int(num) for num in back_str.split()]
                self.back_numbers.extend(numbers)
        
        print(f"提取了 {len(self.front_numbers)} 个前区号码和 {len(self.back_numbers)} 个后区号码")
        return True
    
    def calculate_frequency(self):
        """计算前后区号码出现频率"""
        # 计算前区号码频率
        front_counter = Counter(self.front_numbers)
        total_front = len(self.front_numbers)
        self.front_freq = {num: count/total_front for num, count in front_counter.items()}
        
        # 计算后区号码频率
        back_counter = Counter(self.back_numbers)
        total_back = len(self.back_numbers)
        self.back_freq = {num: count/total_back for num, count in back_counter.items()}
        
        print("频率计算完成")
        return True
    
    def generate_sorted_charts(self):
        """生成按频率排序的前后区号码频率图表"""
        if not self.front_freq or not self.back_freq:
            print("请先计算频率")
            return False
        
        # 创建输出目录
        os.makedirs("analysis_results", exist_ok=True)
        
        # 绘制按频率排序的前后区号码频率图
        plt.figure(figsize=(14, 10))
        
        # 前区号码数据准备（按频率排序）
        front_sorted = sorted(self.front_freq.items(), key=lambda x: x[1], reverse=True)
        front_nums = [item[0] for item in front_sorted]
        front_values = [item[1] for item in front_sorted]
        
        # 创建前区号码条形图（按频率排序）
        plt.subplot(2, 1, 1)
        bars = plt.bar(range(len(front_nums)), front_values, color='skyblue', alpha=0.7)
        plt.title('大乐透前区号码出现频率（按频率排序）', fontsize=16, fontweight='bold')
        plt.xlabel('号码（按频率降序）', fontsize=12)
        plt.ylabel('出现频率', fontsize=12)
        plt.xticks(range(len(front_nums)), front_nums)
        
        # 在条形上添加数值标签
        for i, (bar, value) in enumerate(zip(bars, front_values)):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.0005,
                     f'{value:.3f}', ha='center', va='bottom', fontsize=8)
        
        # 绘制后区号码频率图（按频率排序）
        plt.subplot(2, 1, 2)
        
        # 后区号码数据准备（按频率排序）
        back_sorted = sorted(self.back_freq.items(), key=lambda x: x[1], reverse=True)
        back_nums = [item[0] for item in back_sorted]
        back_values = [item[1] for item in back_sorted]
        
        # 创建后区号码条形图（按频率排序）
        bars = plt.bar(range(len(back_nums)), back_values, color='lightcoral', alpha=0.7)
        plt.title('大乐透后区号码出现频率（按频率排序）', fontsize=16, fontweight='bold')
        plt.xlabel('号码（按频率降序）', fontsize=12)
        plt.ylabel('出现频率', fontsize=12)
        plt.xticks(range(len(back_nums)), back_nums)
        
        # 在条形上添加数值标签
        for i, (bar, value) in enumerate(zip(bars, back_values)):
            height = bar.get_height()
            plt.text(bar.get_x() + bar.get_width()/2., height + 0.0005,
                     f'{value:.3f}', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig('analysis_results/dlottery_frequency_sorted.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("按频率排序的图表已生成并保存到 analysis_results 目录")
        return True
    
    def generate_charts(self):
        """生成前后区号码频率图表（按号码顺序）"""
        if not self.front_freq or not self.back_freq:
            print("请先计算频率")
            return False
        
        # 绘制前区号码频率图（按号码顺序）
        plt.figure(figsize=(14, 8))
        
        # 前区号码数据准备
        front_nums = list(range(1, 36))
        front_values = [self.front_freq.get(num, 0) for num in front_nums]
        
        # 创建前区号码条形图
        plt.subplot(2, 1, 1)
        bars = plt.bar(front_nums, front_values, color='skyblue', alpha=0.7)
        plt.title('大乐透前区号码出现频率（按号码顺序）', fontsize=16, fontweight='bold')
        plt.xlabel('号码', fontsize=12)
        plt.ylabel('出现频率', fontsize=12)
        plt.xticks(front_nums)
        
        # 在条形上添加数值标签
        for bar, value in zip(bars, front_values):
            if value > 0:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height + 0.0005,
                         f'{value:.3f}', ha='center', va='bottom', fontsize=8)
        
        # 绘制后区号码频率图（按号码顺序）
        plt.subplot(2, 1, 2)
        
        # 后区号码数据准备
        back_nums = list(range(1, 13))
        back_values = [self.back_freq.get(num, 0) for num in back_nums]
        
        # 创建后区号码条形图
        bars = plt.bar(back_nums, back_values, color='lightcoral', alpha=0.7)
        plt.title('大乐透后区号码出现频率（按号码顺序）', fontsize=16, fontweight='bold')
        plt.xlabel('号码', fontsize=12)
        plt.ylabel('出现频率', fontsize=12)
        plt.xticks(back_nums)
        
        # 在条形上添加数值标签
        for bar, value in zip(bars, back_values):
            if value > 0:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height + 0.0005,
                         f'{value:.3f}', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig('analysis_results/dlottery_frequency_ordered.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        # 生成热力图
        self.generate_heatmap()
        
        print("按号码顺序的图表已生成并保存到 analysis_results 目录")
        return True
    
    def generate_heatmap(self):
        """生成号码分布热力图"""
        # 创建前区号码分布矩阵
        front_matrix = np.zeros((7, 5))  # 7行5列，对应1-35
        for i in range(7):
            for j in range(5):
                num = i * 5 + j + 1
                if num <= 35:
                    front_matrix[i, j] = self.front_freq.get(num, 0)
        
        # 创建后区号码分布矩阵
        back_matrix = np.zeros((3, 4))  # 3行4列，对应1-12
        for i in range(3):
            for j in range(4):
                num = i * 4 + j + 1
                if num <= 12:
                    back_matrix[i, j] = self.back_freq.get(num, 0)
        
        # 绘制热力图
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # 前区热力图
        im1 = ax1.imshow(front_matrix, cmap='YlOrRd')
        ax1.set_title('前区号码分布热力图', fontsize=14, fontweight='bold')
        ax1.set_xticks(np.arange(5))
        ax1.set_xticklabels([1, 2, 3, 4, 5])
        ax1.set_yticks(np.arange(7))
        ax1.set_yticklabels(['1-5', '6-10', '11-15', '16-20', '21-25', '26-30', '31-35'])
        ax1.set_xlabel('列')
        ax1.set_ylabel('行 (号码范围)')
        
        # 添加数值标签
        for i in range(7):
            for j in range(5):
                num = i * 5 + j + 1
                if num <= 35:
                    text = ax1.text(j, i, f'{num}\n{front_matrix[i, j]:.3f}',
                                   ha="center", va="center", color="black", fontsize=8)
        
        # 后区热力图
        im2 = ax2.imshow(back_matrix, cmap='YlOrRd')
        ax2.set_title('后区号码分布热力图', fontsize=14, fontweight='bold')
        ax2.set_xticks(np.arange(4))
        ax2.set_xticklabels([1, 2, 3, 4])
        ax2.set_yticks(np.arange(3))
        ax2.set_yticklabels(['1-4', '5-8', '9-12'])
        ax2.set_xlabel('列')
        ax2.set_ylabel('行 (号码范围)')
        
        # 添加数值标签
        for i in range(3):
            for j in range(4):
                num = i * 4 + j + 1
                if num <= 12:
                    text = ax2.text(j, i, f'{num}\n{back_matrix[i, j]:.3f}',
                                   ha="center", va="center", color="black", fontsize=8)
        
        # 添加颜色条
        fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)
        fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)
        
        plt.tight_layout()
        plt.savefig('analysis_results/dlottery_heatmap.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def save_results(self):
        """保存分析结果到Excel文件"""
        if not self.front_freq or not self.back_freq:
            print("请先计算频率")
            return False
        
        # 创建结果DataFrame
        front_results = []
        for num in range(1, 36):
            front_results.append({
                '号码': num,
                '出现次数': self.front_numbers.count(num),
                '出现频率': self.front_freq.get(num, 0)
            })
        
        back_results = []
        for num in range(1, 13):
            back_results.append({
                '号码': num,
                '出现次数': self.back_numbers.count(num),
                '出现频率': self.back_freq.get(num, 0)
            })
        
        # 保存到Excel文件
        with pd.ExcelWriter('analysis_results/dlottery_analysis.xlsx') as writer:
            pd.DataFrame(front_results).to_excel(writer, sheet_name='前区分析', index=False)
            pd.DataFrame(back_results).to_excel(writer, sheet_name='后区分析', index=False)
        
        print("分析结果已保存到 analysis_results/dlottery_analysis.xlsx")
        return True
    
    def run_analysis(self):
        """运行完整分析流程"""
        print("开始分析大乐透历史数据...")
        
        # 加载数据
        if not self.load_data():
            return
        
        # 提取号码
        if not self.extract_numbers():
            return
        
        # 计算频率
        if not self.calculate_frequency():
            return
        
        # 生成按号码顺序的图表
        if not self.generate_charts():
            return
        
        # 生成按频率排序的图表
        if not self.generate_sorted_charts():
            return
        
        # 保存结果
        if not self.save_results():
            return
        
        print("分析完成！")

def main():
    # 获取数据文件路径
    data_file = input("请输入大乐透数据文件路径 (默认: number.xlsx): ") or "number.xlsx"
    
    # 创建分析器并运行分析
    analyzer = DLotteryAnalyzer(data_file)
    analyzer.run_analysis()

if __name__ == "__main__":
    main()