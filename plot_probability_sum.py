import pandas as pd
import matplotlib.pyplot as plt
import os

# 设置中文字体支持
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

def plot_probability_sum(data_file='probability_sum_results.xlsx'):
    """
    读取概率和数据并生成折线图
    :param data_file: 包含概率和数据的Excel文件
    """
    try:
        # 检查文件是否存在
        if not os.path.exists(data_file):
            print(f"错误: 文件 {data_file} 不存在")
            return False
        
        # 读取数据
        df = pd.read_excel(data_file)
        print(f"成功读取数据，共 {len(df)} 条记录")
        
        # 确保输出目录存在
        os.makedirs("analysis_results", exist_ok=True)
        
        # 按期号排序（如果期号是数字格式）
        try:
            df['期号'] = df['期号'].astype(int)
            df = df.sort_values('期号')
        except:
            # 如果期号不是纯数字，则按原始顺序
            pass
        
        # 1. 绘制前区概率和折线图
        plt.figure(figsize=(12, 6))
        plt.plot(df['期号'], df['前区概率和'], marker='o', linestyle='-', color='blue', markersize=3)
        plt.title('大乐透前区号码概率和走势图', fontsize=14, fontweight='bold')
        plt.xlabel('期号', fontsize=12)
        plt.ylabel('前区概率和', fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.xticks(rotation=45)  # 旋转x轴标签，避免重叠
        
        # 只显示部分x轴标签，避免过于拥挤
        if len(df) > 20:
            plt.xticks(df['期号'][::len(df)//20])
        
        plt.tight_layout()
        plt.savefig('analysis_results/front_probability_sum.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # 2. 绘制后区概率和折线图
        plt.figure(figsize=(12, 6))
        plt.plot(df['期号'], df['后区概率和'], marker='o', linestyle='-', color='red', markersize=3)
        plt.title('大乐透后区号码概率和走势图', fontsize=14, fontweight='bold')
        plt.xlabel('期号', fontsize=12)
        plt.ylabel('后区概率和', fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.xticks(rotation=45)  # 旋转x轴标签，避免重叠
        
        # 只显示部分x轴标签，避免过于拥挤
        if len(df) > 20:
            plt.xticks(df['期号'][::len(df)//20])
        
        plt.tight_layout()
        plt.savefig('analysis_results/back_probability_sum.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        # 3. 绘制总概率和折线图
        plt.figure(figsize=(12, 6))
        plt.plot(df['期号'], df['总概率和'], marker='o', linestyle='-', color='green', markersize=3)
        plt.title('大乐透号码总概率和走势图', fontsize=14, fontweight='bold')
        plt.xlabel('期号', fontsize=12)
        plt.ylabel('总概率和', fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.xticks(rotation=45)  # 旋转x轴标签，避免重叠
        
        # 只显示部分x轴标签，避免过于拥挤
        if len(df) > 20:
            plt.xticks(df['期号'][::len(df)//20])
        
        plt.tight_layout()
        plt.savefig('analysis_results/total_probability_sum.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("折线图已生成并保存到 analysis_results 目录")
        return True
    
    except Exception as e:
        print(f"生成折线图时出错: {e}")
        return False

def main():
    # 获取数据文件路径
    data_file = input("请输入概率和数据文件路径 (默认: probability_sum_results.xlsx): ") or "probability_sum_results.xlsx"
    
    # 生成折线图
    plot_probability_sum(data_file)

if __name__ == "__main__":
    main()