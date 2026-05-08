#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
系统功能测试脚本
测试后端 API 的核心功能
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000/api/v1"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_test(name):
    print(f"\n{Colors.BLUE}[TEST]{Colors.END} {name}")

def print_success(message):
    print(f"{Colors.GREEN}[OK]{Colors.END} {message}")

def print_error(message):
    print(f"{Colors.RED}[ERROR]{Colors.END} {message}")

def print_warning(message):
    print(f"{Colors.YELLOW}[WARN]{Colors.END} {message}")

def test_health_check():
    """测试健康检查"""
    print_test("Health Check")
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            print_success("Backend is running")
            return True
        else:
            print_error(f"Backend returned status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Cannot connect to backend: {e}")
        return False

def test_settings_api():
    """测试设置 API"""
    print_test("Settings API")
    try:
        response = requests.get(f"{BASE_URL}/settings")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Settings API working")
            print(f"  API Key configured: {data.get('deepseek_api_key_configured')}")
            if data.get('deepseek_api_key_preview'):
                print(f"  API Key preview: {data.get('deepseek_api_key_preview')}")
            return True
        else:
            print_error(f"Settings API failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Settings API error: {e}")
        return False

def test_customers_api():
    """测试客户 API"""
    print_test("Customers API")
    try:
        response = requests.get(f"{BASE_URL}/customers")
        if response.status_code == 200:
            customers = response.json()
            print_success(f"Get customers: {len(customers)} customers found")

            test_customer = {
                "name": "测试客户公司",
                "contact_person": "测试联系人",
                "phone": "13800138000",
                "email": "test@example.com",
                "industry": "测试行业",
                "status": "潜在客户",
                "notes": "这是一个测试客户"
            }

            create_response = requests.post(f"{BASE_URL}/customers", json=test_customer)
            if create_response.status_code in [200, 201]:
                created = create_response.json()
                customer_id = created.get('id')
                print_success(f"Create customer: ID {customer_id}")

                detail_response = requests.get(f"{BASE_URL}/customers/{customer_id}")
                if detail_response.status_code == 200:
                    print_success(f"Get customer detail: {created.get('name')}")

                    delete_response = requests.delete(f"{BASE_URL}/customers/{customer_id}")
                    if delete_response.status_code == 200:
                        print_success("Delete customer: Cleanup successful")
                        return True
                    else:
                        print_warning("Delete customer failed")
                        return True
            else:
                print_error(f"Create customer failed: {create_response.status_code}")
                return False
        else:
            print_error(f"Get customers failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Customers API error: {e}")
        return False

def main():
    print(f"\n{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}销售助手系统测试{Colors.END}")
    print(f"{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    tests = [
        ("Health Check", test_health_check),
        ("Settings API", test_settings_api),
        ("Customers API", test_customers_api),
    ]

    results = []
    for name, test_func in tests:
        result = test_func()
        results.append((name, result))

    print(f"\n{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}测试总结{Colors.END}")
    print(f"{Colors.BLUE}{'='*60}{Colors.END}")

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = f"{Colors.GREEN}PASS{Colors.END}" if result else f"{Colors.RED}FAIL{Colors.END}"
        print(f"{status} - {name}")

    print(f"\n{Colors.BLUE}Total:{Colors.END} {passed}/{total} tests passed")

    if passed == total:
        print(f"\n{Colors.GREEN}[OK] All tests passed!{Colors.END}")
        return 0
    else:
        print(f"\n{Colors.RED}[ERROR] Some tests failed{Colors.END}")
        return 1

if __name__ == "__main__":
    exit(main())
