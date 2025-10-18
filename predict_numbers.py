import pandas as pd
import numpy as np
import os
import random
from read_probability import read_lottery_probability
from checker import DLotteryChecker

def load_probability_sum_data(file_path='probability_sum_results.xlsx'):
    """
    加载概率和数据
    :param file_path: 概率和数据文件路径
    :return: 加载的DataFrame
    """
    try:
        if not os.path.exists(file_path):
            print(f"错误: 文件 {file_path} 不存在")
            return None
        
        df = pd.read_excel(file_path)
        print(f"成功加载概率和数据，共 {len(df)} 条记录")
        return df
    except Exception as e:
        print(f"加载概率和数据失败: {e}")
        return None

def generate_best_probability_combination(front_prob, back_prob):
    """
    生成最可能中奖的号码组合（选择概率最高的号码）
    :param front_prob: 前区号码概率字典
    :param back_prob: 后区号码概率字典
    :return: 最可能中奖的号码组合 (前区列表, 后区列表)
    """
    # 按概率从高到低排序号码
    sorted_front = sorted(front_prob.items(), key=lambda x: x[1], reverse=True)
    sorted_back = sorted(back_prob.items(), key=lambda x: x[1], reverse=True)
    
    # 选择概率最高的前区5个号码和后区2个号码
    best_front = [num for num, _ in sorted_front[:5]]
    best_back = [num for num, _ in sorted_back[:2]]
    
    # 排序号码
    best_front.sort()
    best_back.sort()
    
    return (best_front, best_back)

def generate_numbers_by_probability(front_prob, back_prob, num_sets=5):
    """
    根据概率生成号码组合
    :param front_prob: 前区号码概率字典
    :param back_prob: 后区号码概率字典
    :param num_sets: 生成的号码组数
    :return: 生成的号码组合列表
    """
    generated_sets = []
    
    # 创建前区和后区号码列表
    front_numbers = list(front_prob.keys())
    back_numbers = list(back_prob.keys())
    
    # 创建概率权重列表
    front_weights = [front_prob[num] for num in front_numbers]
    back_weights = [back_prob[num] for num in back_numbers]
    
    # 归一化权重
    front_weights = np.array(front_weights) / sum(front_weights)
    back_weights = np.array(back_weights) / sum(back_weights)
    
    for _ in range(num_sets):
        # 根据概率选择前区号码
        selected_front = []
        available_front = front_numbers.copy()
        available_weights = front_weights.copy()
        
        for _ in range(5):  # 前区需要5个号码
            # 归一化当前可用号码的权重
            if sum(available_weights) > 0:
                current_weights = available_weights / sum(available_weights)
            else:
                current_weights = None
            
            # 根据概率选择一个号码
            idx = np.random.choice(len(available_front), p=current_weights)
            selected_num = available_front[idx]
            selected_front.append(selected_num)
            
            # 从可用列表中移除已选号码
            available_front.pop(idx)
            available_weights = np.delete(available_weights, idx)
        
        # 根据概率选择后区号码
        selected_back = []
        available_back = back_numbers.copy()
        available_weights = back_weights.copy()
        
        for _ in range(2):  # 后区需要2个号码
            # 归一化当前可用号码的权重
            if sum(available_weights) > 0:
                current_weights = available_weights / sum(available_weights)
            else:
                current_weights = None
            
            # 根据概率选择一个号码
            idx = np.random.choice(len(available_back), p=current_weights)
            selected_num = available_back[idx]
            selected_back.append(selected_num)
            
            # 从可用列表中移除已选号码
            available_back.pop(idx)
            available_weights = np.delete(available_weights, idx)
        
        # 排序号码
        selected_front.sort()
        selected_back.sort()
        
        generated_sets.append((selected_front, selected_back))
    
    return generated_sets

def verify_with_checker(number_sets, history_file='number.xlsx'):
    """
    使用checker验证生成的号码是否出现在历史记录中
    :param number_sets: 生成的号码组合列表
    :param history_file: 历史数据文件
    :return: 元组 (验证通过的号码组合列表, 检查结果字典)
    """
    # 初始化checker
    checker = DLotteryChecker(history_file)
    checker.load_data()
    checker.process_history_data()
    
    verified_sets = []
    check_results = {}

    for front_nums, back_nums in number_sets:
        # 转换为checker需要的格式
        front_str_nums = [f"{int(num):02d}" for num in front_nums]
        back_str_nums = [f"{int(num):02d}" for num in back_nums]
        
        # 生成组合的唯一标识
        combo_key = f"前区: {' '.join(front_str_nums)} | 后区: {' '.join(back_str_nums)}"
        # 检查是否在历史记录中出现过
        is_duplicate = checker.check_numbers(front_str_nums, back_str_nums)
        
        # 记录检查结果
        if is_duplicate:
            check_results[combo_key] = "不推荐"
        else:
            check_results[combo_key] = "推荐"
            verified_sets.append((front_nums, back_nums))

    return verified_sets, check_results

def calculate_probability_sum(number_set, front_prob, back_prob):
    """
    计算号码组合的概率和
    :param number_set: 号码组合元组 (前区列表, 后区列表)
    :param front_prob: 前区号码概率字典
    :param back_prob: 后区号码概率字典
    :return: 前区概率和, 后区概率和, 总概率和
    """
    front_nums, back_nums = number_set
    
    # 计算前区号码概率之和
    front_prob_sum = sum(front_prob.get(num, 0) for num in front_nums)
    
    # 计算后区号码概率之和
    back_prob_sum = sum(back_prob.get(num, 0) for num in back_nums)
    
    # 计算总概率之和
    total_prob_sum = front_prob_sum + back_prob_sum
    
    return front_prob_sum, back_prob_sum, total_prob_sum

def format_number_set(number_set, front_prob, back_prob):
    """
    格式化号码组合为易读格式，包括概率信息
    :param number_set: 号码组合元组 (前区列表, 后区列表)
    :param front_prob: 前区号码概率字典
    :param back_prob: 后区号码概率字典
    :return: 格式化的字符串
    """
    front_nums, back_nums = number_set
    front_str = " ".join([f"{int(num):02d}" for num in front_nums])
    back_str = " ".join([f"{int(num):02d}" for num in back_nums])
    
    # 计算概率和
    front_prob_sum, back_prob_sum, total_prob_sum = calculate_probability_sum(number_set, front_prob, back_prob)
    
    return f"前区: {front_str} | 后区: {back_str} | 概率: 前区={front_prob_sum:.6f}, 后区={back_prob_sum:.6f}, 总和={total_prob_sum:.6f}"

def main():
    # 获取文件路径
    probability_file = input("请输入概率数据文件路径 (默认: analysis_results/dlottery_analysis.xlsx): ") or "analysis_results/dlottery_analysis.xlsx"
    history_file = input("请输入历史数据文件路径 (默认: number.xlsx): ") or "number.xlsx"
    num_sets = int(input("请输入要生成的号码组数 (默认: 5): ") or "5")
    
    # 读取概率数据
    front_prob, back_prob = read_lottery_probability(probability_file)
    if front_prob is None or back_prob is None:
        print("读取概率数据失败")
        return
    
    # # 生成最可能中奖的号码组合
    # best_front, best_back = generate_best_probability_combination(front_prob, back_prob)
    # print("\n预测最可能中奖的号码组合：")
    # best_formatted = format_number_set((best_front, best_back), front_prob, back_prob)
    # print(f"最佳组合: {best_formatted}")
    
    # # 检查最佳组合是否在历史记录中出现过
    # best_verified, best_check_results = verify_with_checker([(best_front, best_back)], history_file)
    
    # # 显示检查结果
    # for combo, result in best_check_results.items():
    #     print(f"检查结果: {result}")
    
    print("\n开始生成随机号码组合...")
    
    # 生成号码组合
    generated_sets = generate_numbers_by_probability(front_prob, back_prob, num_sets * 2)  # 生成更多组合，以便筛选
    
    # 验证号码组合
    print("验证号码组合是否在历史记录中出现过...")
    verified_sets, check_results = verify_with_checker(generated_sets, history_file)
    
    # 如果验证通过的组合不足，继续生成
    attempts = 1
    while len(verified_sets) < num_sets and attempts < 5:
        print(f"验证通过的组合不足，继续生成... (尝试 {attempts}/5)")
        additional_sets = generate_numbers_by_probability(front_prob, back_prob, num_sets)
        additional_verified, additional_results = verify_with_checker(additional_sets, history_file)
        verified_sets.extend(additional_verified)
        check_results.update(additional_results)
        attempts += 1
    
    # 选择指定数量的组合
    final_sets = verified_sets[:num_sets]
    
    # 显示结果
    print(f"\n成功生成 {len(final_sets)} 组随机号码组合:")
    for i, number_set in enumerate(final_sets, 1):
        formatted_set = format_number_set(number_set, front_prob, back_prob)
        print(f"组合 {i}: {formatted_set}")
        
        # 查找并显示检查结果
        front_str_nums = [f"{int(num):02d}" for num in number_set[0]]
        back_str_nums = [f"{int(num):02d}" for num in number_set[1]]
        combo_key = f"前区: {' '.join(front_str_nums)} | 后区: {' '.join(back_str_nums)}"
        
        if combo_key in check_results:
            print(f"    检查结果: {check_results[combo_key]}")

if __name__ == "__main__":
    main()