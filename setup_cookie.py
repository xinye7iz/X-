"""
Cookie配置工具
用于配置X/Twitter账号的Cookie，以便下载需要登录的内容
"""

import os
import requests
from pathlib import Path

# 全局会话（复用连接）
session = requests.Session()
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json,*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
})

# 测试用的轻量级GraphQL查询（不触发实际下载）
TEST_GRAPHQL_QUERY = '''
query TestQuery($variables: TweetResultByRestIdVariables!) {
  tweet_result_by_rest_id(input: $variables) {
    result {
      __typename
      legacy {
        full_text
      }
    }
  }
}
'''

TEST_VARIABLES = {
    'variables': {
        'tweetId': '1869445449275490765'  # 一个已知有效的推文ID
    }
}


def create_cookie_template():
    """创建Cookie模板文件"""
    
    cookie_file = "cookies.txt"
    
    if os.path.exists(cookie_file):
        print(f"⚠️  Cookie文件已存在: {cookie_file}")
        choice = input("是否覆盖? (y/n): ").strip().lower()
        if choice != 'y':
            return
    
    print("=" * 60)
    print("X/Twitter Cookie 配置指南")
    print("=" * 60)
    
    print("\n📋 获取Cookie的步骤:")
    print("-" * 60)
    
    print("\n1️⃣  打开浏览器（Chrome/Edge/Firefox）")
    print("   登录你的X/Twitter账号")
    
    print("\n2️⃣  打开开发者工具")
    print("   - Chrome/Edge: 按 F12 或 Ctrl+Shift+I")
    print("   - Firefox: 按 F12 或 Ctrl+Shift+I")
    
    print("\n3️⃣  切换到 Application（应用）标签")
    
    print("\n4️⃣  在左侧边栏选择 Cookies -> x.com 或 twitter.com")
    
    print("\n5️⃣  找到以下两个关键Cookie值（必需）：")
    print("   • auth_token：用于身份验证（必须）")
    print("   • ct0：用于CSRF防护（必须）")
    
    print("\n6️⃣  复制这两个Cookie的Value值")
    
    print("\n7️⃣  编辑 cookies.txt 文件，替换示例中的值")
    print("   例如：将 'your_auth_token_here' 替换为实际的auth_token值")
    print("   注意：必须同时配置auth_token和ct0才能下载受保护内容")
    
    print("\n" + "=" * 60)
    print("\nNetscape Cookie格式说明:")
    print("-" * 60)
    print("Netscape格式要求每行包含7个字段，用制表符分隔：")
    print("Domain\tIncludeSubdomains\tPath\tSecure\tExpires\tName\tValue")
    print("例如：x.com\tTRUE\t/\tFALSE\t0\tauth_token\tyour_actual_value")
    print("\n✓ 此格式是yt-dlp必需的，原始Cookie字符串格式不被支持")
    print("=" * 60)
    
    # 创建Netscape格式的Cookie模板文件
    template_content = """# Netscape HTTP Cookie File
# https://curl.se/docs/http-cookies.html

# Domain\tIncludeSubdomains\tPath\tSecure\tExpires\tName\tValue
# Example for X/Twitter:
# x.com\tTRUE\t/\tFALSE\t0\tauth_token\tyour_auth_token_here
# x.com\tTRUE\t/\tFALSE\t0\tct0\tyour_csrf_token_here
# twitter.com\tTRUE\t/\tFALSE\t0\tauth_token\tyour_auth_token_here
# twitter.com\tTRUE\t/\tFALSE\t0\tct0\tyour_csrf_token_here

# Please replace the example values above with your actual cookies
# To get your cookies:
# 1. Login to X/Twitter in your browser
# 2. Open Developer Tools (F12)
# 3. Go to Application tab -> Cookies -> x.com or twitter.com
# 4. Copy the auth_token and ct0 cookie values
# 5. Replace the example values in this file

# Note: This file must be in Netscape format for yt-dlp to work properly
"""
    
    with open(cookie_file, 'w', encoding='utf-8') as f:
        f.write(template_content)
    
    print(f"\n✓ 已创建模板文件: {cookie_file}")
    print("\n请按照上述步骤获取Cookie并编辑该文件")
    print("\n配置完成后，程序会自动使用该Cookie下载内容")


def check_cookie_file():
    """检查Cookie文件是否存在并验证格式"""
    cookie_file = "cookies.txt"
    
    if os.path.exists(cookie_file):
        with open(cookie_file, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        
        # 检查是否有实际内容（不是注释或空行）
        lines = [line for line in content.split('\n') 
                if line.strip() and not line.strip().startswith('#')]
        
        # 检查是否包含有效的Netscape格式cookie行
        valid_cookie_lines = []
        auth_token_found = False
        ct0_found = False
        
        for line in lines:
            # Netscape格式cookie行应该包含制表符分隔的字段
            # 至少应该有7个字段：Domain, IncludeSubdomains, Path, Secure, Expires, Name, Value
            if '\t' in line:
                fields = line.split('\t')
                if len(fields) >= 7:
                    # 检查第6个字段（Name）和第7个字段（Value）是否非空
                    name = fields[5].strip()
                    value = fields[6].strip()
                    if name and value:
                        valid_cookie_lines.append(line)
                        if name.lower() == 'auth_token':
                            auth_token_found = True
                        elif name.lower() == 'ct0':
                            ct0_found = True
        
        if valid_cookie_lines:
            print(f"✓ 发现Cookie文件: {cookie_file}")
            print(f"  包含 {len(valid_cookie_lines)} 行有效Cookie数据")
            
            if auth_token_found and ct0_found:
                print("  ✓ 已配置必需的 auth_token 和 ct0")
                # 尝试轻量级GraphQL验证
                print("  🧪 正在验证Cookie有效性（不下载，仅测试）...")
                try:
                    # 构建cookies字典
                    cookies_dict = {}
                    for line in lines:
                        if '\t' in line:
                            fields = line.split('\t')
                            if len(fields) >= 7:
                                name = fields[5].strip()
                                value = fields[6].strip()
                                if name.lower() in ['auth_token', 'ct0']:
                                    cookies_dict[name.lower()] = value
                    
                    if 'auth_token' in cookies_dict and 'ct0' in cookies_dict:
                        # 添加必要headers
                        headers = {
                            'x-csrf-token': cookies_dict['ct0'],
                            'x-twitter-auth-type': 'OAuth2Session',
                            'x-twitter-active-user': 'yes',
                        }
                        
                        # 发送GraphQL请求
                        response = session.post(
                            'https://x.com/i/api/graphql/49a3vFyH8YJzZVjWfCqQwA/TweetResultByRestId',
                            json={
                                'queryId': '49a3vFyH8YJzZVjWfCqQwA',
                                'variables': {'tweetId': '1869445449275490765'},
                                'features': {'responsive_web_graphql_exclude_directive_enabled': True}
                            },
                            cookies=cookies_dict,
                            headers=headers,
                            timeout=10
                        )
                        
                        if response.status_code == 200:
                            print("  ✅ Cookie验证通过！可正常访问X平台API")
                        elif response.status_code == 403:
                            print("  ❌ Cookie已过期或无效（HTTP 403）")
                            print("     💡 解决方案：请重新从浏览器复制 auth_token 和 ct0")
                        else:
                            print(f"  ⚠️  API返回异常状态码: {response.status_code}")
                    else:
                        print("  ⚠️  无法提取 auth_token/ct0 值进行验证")
                except Exception as e:
                    print(f"  ⚠️  验证失败: {e}")
                    print("     💡 可能原因：网络问题、X平台接口变更、或Cookie已失效")
            else:
                print("  ⚠️  缺少必需Cookie：")
                if not auth_token_found:
                    print("    • auth_token（身份验证）")
                if not ct0_found:
                    print("    • ct0（CSRF防护）")
                print("  💡 提示：如下载失败，请运行本工具刷新 Cookie")
            
            return True
        else:
            print(f"⚠️  Cookie文件存在但未配置有效Cookie")
            print("   请确保使用Netscape格式，每行包含7个制表符分隔的字段")
            print("   示例：x.com\tTRUE\t/\tFALSE\t0\tauth_token\tyour_value")
            return False
    else:
        print(f"✗ 未找到Cookie文件: {cookie_file}")
        return False


def main():
    print("=" * 60)
    print("X/Twitter Cookie 配置工具")
    print("=" * 60)
    
    # 检查现有Cookie
    has_cookie = check_cookie_file()
    
    if not has_cookie:
        print("\n需要配置Cookie吗？")
        choice = input("是否创建Cookie模板? (y/n): ").strip().lower()
        
        if choice == 'y':
            create_cookie_template()
            print("\n💡 提示:")
            print("  配置Cookie后，可以下载:")
            print("  - 需要登录才能查看的内容")
            print("  - 私密账号的推文")
            print("  - 年龄限制的内容")
            print("  - 受保护的媒体内容")
            print("\n⚠️  注意：必须使用Netscape格式cookies.txt文件，原始Cookie字符串格式不被支持")
    else:
        print("\n✓ Cookie已配置")
        print("\n如需更新Cookie，请编辑 cookies.txt 文件")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
