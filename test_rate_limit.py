# -*- coding: utf-8 -*-
"""
测试频率限制功能
"""
import time
from adata.common import requests

# 测试默认频率限制（30次/分钟）
def test_default_rate_limit():
    print("测试默认频率限制（30次/分钟）...")
    start_time = time.time()
    for i in range(35):
        try:
            res = requests.request('get', 'https://www.baidu.com')
            print(f"请求 {i+1}: 状态码 {res.status_code}")
        except Exception as e:
            print(f"请求 {i+1}: 错误 {e}")
    end_time = time.time()
    print(f"测试完成，耗时 {end_time - start_time:.2f} 秒")

# 测试自定义频率限制
def test_custom_rate_limit():
    print("\n测试自定义频率限制（5次/分钟）...")
    # 设置频率限制
    requests.set_rate_limit('www.google.com', 5)
    start_time = time.time()
    for i in range(10):
        try:
            res = requests.request('get', 'https://www.google.com')
            print(f"请求 {i+1}: 状态码 {res.status_code}")
        except Exception as e:
            print(f"请求 {i+1}: 错误 {e}")
    end_time = time.time()
    print(f"测试完成，耗时 {end_time - start_time:.2f} 秒")

if __name__ == "__main__":
    test_default_rate_limit()
    test_custom_rate_limit()
