"""
data_cleaning.py

Singapore HDB Resale Price Analysis
数据清洗与预处理函数模块
"""

import pandas as pd


def parse_lease(lease_str: str) -> int:
    """
    将剩余租约字符串转换为总月数。
    例如: "61 years 04 months" -> 736
    """
    years = int(lease_str.split('years')[0].strip())
    months = 0
    if 'month' in lease_str:
        months = int(lease_str.split('years')[1].strip().split('month')[0].strip())
    return years * 12 + months


def load_and_clean_data(filepath: str) -> pd.DataFrame:
    """
    读取原始 HDB 转售数据并完成清洗与特征转换。

    清洗步骤:
        1. storey_range -> storey_mid (取楼层区间中间值)
        2. remaining_lease -> remaining_lease_months (转换为总月数)
        3. month -> datetime, 并提取 year
        4. 过滤 floor_area_sqm > 300 的异常值
        5. flat_type 转为有序分类，便于绘图排序

    参数:
        filepath: HDB_resale.csv 文件路径

    返回:
        清洗后的 DataFrame
    """
    df = pd.read_csv(filepath)

    # 1. 楼层取中间值
    df['storey_mid'] = (
        df['storey_range']
        .str.extract(r'(\d+) TO (\d+)')
        .astype(float)
        .mean(axis=1)
    )

    # 2. 剩余租约转月数
    df['remaining_lease_months'] = df['remaining_lease'].apply(parse_lease)

    # 3. 日期转换并提取年份
    df['month'] = pd.to_datetime(df['month'])
    df['year'] = df['month'].dt.year

    # 4. 过滤面积异常值
    df = df[df['floor_area_sqm'] <= 300]

    # 5. 房型设定有序分类
    room_order = ['1 ROOM', '2 ROOM', '3 ROOM', '4 ROOM', '5 ROOM',
                   'EXECUTIVE', 'MULTI-GENERATION']
    df['flat_type'] = pd.Categorical(df['flat_type'], categories=room_order, ordered=True)

    return df