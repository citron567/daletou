import pandas as pd
import os

def read_lottery_probability(file_path='analysis_results/dlottery_analysis.xlsx'):
    """
    读取大乐透分析结果中的号码概率数据
    :param file_path: 分析结果Excel文件路径
    :return: 前区概率字典, 后区概率字典
    """
    try:
        # 检查文件是否存在
        if not os.path.exists(file_path):
            print(f"错误: 文件 {file_path} 不存在")
            return None, None
        
        # 读取前区数据
        front_df = pd.read_excel(file_path, sheet_name='前区分析')
        front_prob = {}
        for _, row in front_df.iterrows():
            front_prob[row['号码']] = row['出现频率']
        
        # 读取后区数据
        back_df = pd.read_excel(file_path, sheet_name='后区分析')
        back_prob = {}
        for _, row in back_df.iterrows():
            back_prob[row['号码']] = row['出现频率']
        
        print(f"成功读取概率数据: 前区 {len(front_prob)} 个号码, 后区 {len(back_prob)} 个号码")
        return front_prob, back_prob
    
    except Exception as e:
        print(f"读取概率数据时出错: {e}")
        return None, None

def display_probability(front_prob, back_prob):
    """
    显示号码概率数据
    :param front_prob: 前区概率字典
    :param back_prob: 后区概率字典
    """
    if front_prob is None or back_prob is None:
        return
    
    print("\n前区号码概率:")
    print("-" * 50)
    print("号码\t概率")
    for num in sorted(front_prob.keys()):
        print(f"{num}\t{front_prob[num]:.6f}")
    
    print("\n后区号码概率:")
    print("-" * 50)
    print("号码\t概率")
    for num in sorted(back_prob.keys()):
        print(f"{num}\t{back_prob[num]:.6f}")

def main():
    # 获取分析结果文件路径
    file_path = input("请输入分析结果文件路径 (默认: analysis_results/dlottery_analysis.xlsx): ") or "analysis_results/dlottery_analysis.xlsx"
    
    # 读取概率数据
    front_prob, back_prob = read_lottery_probability(file_path)
    
    # 显示概率数据
    display_probability(front_prob, back_prob)
    
    # 返回概率数据供其他程序使用
    return front_prob, back_prob

if __name__ == "__main__":
    main()