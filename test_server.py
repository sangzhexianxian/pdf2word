"""
测试服务器连接和依赖的简单脚本
"""
import requests
import sys

def test_server():
    base_url = "http://localhost:5000"
    
    print("=" * 50)
    print("测试PDF转Word服务器")
    print("=" * 50)
    
    # 测试健康检查端点
    print("\n1. 测试健康检查端点...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ 服务器运行正常")
            print(f"  - 状态: {data.get('status')}")
            print(f"  - PDF转换库: {'可用' if data.get('pdf2docx_available') else '不可用'}")
            if not data.get('pdf2docx_available'):
                print("\n⚠ 警告: pdf2docx库未安装!")
                print("  请运行: pip install pdf2docx")
        else:
            print(f"✗ 服务器返回错误状态码: {response.status_code}")
            print(f"  响应: {response.text[:200]}")
    except requests.exceptions.ConnectionError:
        print("✗ 无法连接到服务器")
        print("  请确保服务器正在运行: python app.py")
        return False
    except Exception as e:
        print(f"✗ 测试失败: {e}")
        return False
    
    # 测试主页
    print("\n2. 测试主页...")
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✓ 主页可访问")
        else:
            print(f"✗ 主页返回错误: {response.status_code}")
    except Exception as e:
        print(f"✗ 测试失败: {e}")
    
    print("\n" + "=" * 50)
    print("测试完成!")
    print("=" * 50)
    
    return True

if __name__ == "__main__":
    try:
        test_server()
    except KeyboardInterrupt:
        print("\n测试中断")
        sys.exit(1)

