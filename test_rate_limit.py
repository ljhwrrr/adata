#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试频率限制功能
"""

import time
from adata.common.utils.sunrequests import sun_requests

# 测试同一个域名的请求频率限制
def test_rate_limit():
    print("开始测试频率限制功能...")
    
    # 设置测试域名的限制为5次/分钟
    test_domain = "api.example.com"
    sun_requests.set_rate_limit(test_domain, 5)
    
    # 构造测试URL
    test_url = f"https://{test_domain}/test"
    
    # 记录开始时间
    start_time = time.time()
    
    # 发送6次请求，应该前5次成功，第6次被限制
    for i in range(6):
        print(f"发送第{i+1}次请求...")
        # 这里我们不实际发送请求，只测试频率限制逻辑
        # 模拟请求，实际会调用_check_rate_limit方法
        # 由于我们的实现中，_check_rate_limit是私有的，我们通过实际调用request方法来测试
        # 但为了避免实际发送网络请求，我们可以稍微修改测试方法
        
        # 直接测试_check_rate_limit方法
        from urllib.parse import urlparse
        domain = urlparse(test_url).netloc
        result = sun_requests._check_rate_limit(domain)
        print(f"第{i+1}次请求结果: {'允许' if result else '限制'}")
        
        # 短暂等待，避免时间因素影响测试
        time.sleep(0.1)
    
    # 等待一分钟后再次测试
    print("\n等待61秒后再次测试...")
    time.sleep(61)
    
    # 再次发送请求，应该可以成功
    domain = urlparse(test_url).netloc
    result = sun_requests._check_rate_limit(domain)
    print(f"一分钟后请求结果: {'允许' if result else '限制'}")
    
    print("\n测试完成！")

if __name__ == "__main__":
    test_rate_limit()
