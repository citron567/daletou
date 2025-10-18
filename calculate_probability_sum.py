import pandas as pd
import os
from read_probability import read_lottery_probability

def calculate_probability_sum(lottery_data_file='number.xlsx', probability_file='analysis_results/dlottery_analysis.xlsx'):
    """
    读取每期大乐透号码，计算每期号码的概率之和
    :param lottery_data_file: 包含历史开奖号码的Excel文件
    :param probability_file: 包含号码概率的Excel文件
    :return: 包含概率之和的DataFrame
    """
    try:
        # 检查文件是否存在
        if not os.path.exists(lottery_data_file):
            print(f"错误: 文件 {lottery_data_file} 不存在")
            return None
        
        if not os.path.exists(probability_file):
            print(f"错误: 文件 {probability_file} 不存在")
            return None
        
        # 读取号码概率数据
        front_prob, back_prob = read_lottery_probability(probability_file)
        if front_prob is None or back_prob is None:
            print("读取概率数据失败")
            return None
        
        # 读取历史开奖号码
        lottery_df = pd.read_excel(lottery_data_file)
        print(f"成功读取历史开奖数据，共 {len(lottery_df)} 条记录")
        
        # 计算每期号码的概率之和
        results = []
        for _, row in lottery_df.iterrows():
            try:
                # 获取前区号码
                front_str = str(row.get('前区', ''))
                front_numbers = [int(num) for num in front_str.split()] if front_str and front_str != 'nan' else []
                
                # 获取后区号码
                back_str = str(row.get('后区', ''))
                back_numbers = [int(num) for num in back_str.split()] if back_str and back_str != 'nan' else []
                
                # 计算前区号码概率之和
                front_prob_sum = sum(front_prob.get(num, 0) for num in front_numbers)
                
                # 计算后区号码概率之和
                back_prob_sum = sum(back_prob.get(num, 0) for num in back_numbers)
                
                # 计算总概率之和
                total_prob_sum = front_prob_sum + back_prob_sum
                
                # 保存结果
                result = {
                    '期号': row.get('期号', ''),
                    '开奖日期': row.get('开奖日期', ''),
                    '前区': front_str,
                    '后区': back_str,
                    '前区概率和': front_prob_sum,
                    '后区概率和': back_prob_sum,
                    '总概率和': total_prob_sum
                }
                results.append(result)
            except Exception as e:
                print(f"处理第 {row.get('期号', '未知')} 期数据时出错: {e}")
                continue
        
        # 创建结果DataFrame
        result_df = pd.DataFrame(results)
        return result_df
    
    except Exception as e:
        print(f"计算概率之和时出错: {e}")
        return None

def save_results(result_df, output_file='probability_sum_results.xlsx'):
    """
    保存结果到Excel文件
    :param result_df: 包含概率之和的DataFrame
    :param output_file: 输出文件路径
    """
    if result_df is None or len(result_df) == 0:
        print("没有结果可保存")
        return False
    
    try:
        # 保存结果
        result_df.to_excel(output_file, index=False)
        print(f"结果已保存到 {output_file}")
        return True
    except Exception as e:
        print(f"保存结果时出错: {e}")
        return False

def main():
    # 获取文件路径
    lottery_data_file = input("请输入历史开奖数据文件路径 (默认: number.xlsx): ") or "number.xlsx"
    probability_file = input("请输入概率数据文件路径 (默认: analysis_results/dlottery_analysis.xlsx): ") or "analysis_results/dlottery_analysis.xlsx"
    output_file = input("请输入输出文件路径 (默认: probability_sum_results.xlsx): ") or "probability_sum_results.xlsx"
    
    # 计算概率之和
    result_df = calculate_probability_sum(lottery_data_file, probability_file)
    
    # 保存结果
    if result_df is not None:
        # 显示部分结果
        print("\n计算结果示例 (前5条):")
        print(result_df.head())
        
        # 保存结果
        save_results(result_df, output_file)

if __name__ == "__main__":
    main()