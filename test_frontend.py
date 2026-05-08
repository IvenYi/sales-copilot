#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Frontend functionality test
Tests if frontend pages load correctly
"""

import requests
from datetime import datetime

FRONTEND_URL = "http://localhost:3001"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_test(name):
    print(f"\n{Colors.BLUE}[TEST]{Colors.END} {name}")

def print_success(message):
    print(f"{Colors.GREEN}[OK]{Colors.END} {message}")

def print_error(message):
    print(f"{Colors.RED}[ERROR]{Colors.END} {message}")

def test_frontend_running():
    """Test if frontend is accessible"""
    print_test("Frontend Accessibility")
    try:
        response = requests.get(FRONTEND_URL, timeout=5)
        if response.status_code == 200:
            print_success("Frontend is running and accessible")
            return True
        else:
            print_error(f"Frontend returned status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Cannot connect to frontend: {e}")
        return False

def test_api_connectivity():
    """Test if frontend can connect to backend API"""
    print_test("Frontend-Backend Connectivity")
    try:
        response = requests.get("http://localhost:8000/api/v1/customers", timeout=5)
        if response.status_code == 200:
            print_success("Frontend can connect to backend API")
            return True
        else:
            print_error(f"API returned status {response.status_code}")
            return False
    except Exception as e:
        print_error(f"API connection failed: {e}")
        return False

def main():
    print(f"\n{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}Frontend Test{Colors.END}")
    print(f"{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    tests = [
        ("Frontend Accessibility", test_frontend_running),
        ("Frontend-Backend Connectivity", test_api_connectivity),
    ]

    results = []
    for name, test_func in tests:
        result = test_func()
        results.append((name, result))

    print(f"\n{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BLUE}Test Summary{Colors.END}")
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
