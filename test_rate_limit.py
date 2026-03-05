# -*- coding: utf-8 -*-
"""
测试频率限制功能
"""
import time
from adata.common.utils import requests

# 测试1: 验证默认频率限制（每分钟30次）
print("=" * 50)
print("测试1: 验证默认频率限制（每分钟30次）")
print("=" * 50)

# 连续发起请求，观察是否有延迟
url = "http://push2his.eastmoney.com/api/qt/stock/kline/get"
start_time = time.time()

for i in range(5):
    req_start = time.time()
    try:
        res = requests.request(method='get', url=url, timeout=2)
        print(f"请求 {i+1}: 状态码={res.status_code}, 耗时={time.time()-req_start:.2f}s")
    except Exception as e:
        print(f"请求 {i+1}: 失败 - {e}")

print(f"总耗时: {time.time()-start_time:.2f}s")

# 测试2: 设置特定域名的频率限制
print("\n" + "=" * 50)
print("测试2: 设置特定域名的频率限制为每分钟5次")
print("=" * 50)

requests.set_rate_limit("push2his.eastmoney.com", 5)

start_time = time.time()
for i in range(3):
    req_start = time.time()
    try:
        res = requests.request(method='get', url=url, timeout=2)
        print(f"请求 {i+1}: 状态码={res.status_code}, 耗时={time.time()-req_start:.2f}s")
    except Exception as e:
        print(f"请求 {i+1}: 失败 - {e}")

print(f"总耗时: {time.time()-start_time:.2f}s")

# 测试3: 修改默认频率限制
print("\n" + "=" * 50)
print("测试3: 修改默认频率限制为每分钟10次")
print("=" * 50)

requests.set_default_rate_limit(10)

url2 = "https://push2.eastmoney.com/api/qt/stock/trends2/get"
start_time = time.time()
for i in range(3):
    req_start = time.time()
    try:
        res = requests.request(method='get', url=url2, timeout=2)
        print(f"请求 {i+1}: 状态码={res.status_code}, 耗时={time.time()-req_start:.2f}s")
    except Exception as e:
        print(f"请求 {i+1}: 失败 - {e}")

print(f"总耗时: {time.time()-start_time:.2f}s")

print("\n" + "=" * 50)
print("测试完成！")
print("=" * 50)
