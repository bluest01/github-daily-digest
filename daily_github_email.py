#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GitHub 每日速报邮件脚本 - 云端版本（GitHub Actions）
支持通过环境变量配置
"""

import os
import sys
import requests
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# ========== 从环境变量读取配置 ==========
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.qq.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SENDER_EMAIL = os.getenv("SENDER_EMAIL", "277780670@qq.com")
SENDER_PASSWORD = os.getenv("SENDER_PASSWORD", "ylfomzhgmgkzbgfj")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL", "277780670@qq.com")

# 验证必须的配置
if not all([SENDER_EMAIL, SENDER_PASSWORD, RECIPIENT_EMAIL]):
    print("❌ 错误：邮件配置不完整，请检查环境变量")
    sys.exit(1)

# GitHub API 配置
GITHUB_API = "https://api.github.com/search/repositories"

def get_trending_repos():
    """获取 GitHub 热门项目"""
    try:
        params = {
            'q': 'stars:>5000',
            'sort': 'stars',
            'order': 'desc',
            'per_page': 8
        }
        headers = {'User-Agent': 'Daily-GitHub-Digest'}
        
        resp = requests.get(GITHUB_API, params=params, headers=headers, timeout=10, verify=False)
        
        if resp.status_code == 200:
            data = resp.json()
            repos = []
            for item in data.get('items', [])[:8]:
                repo = {
                    'name': item.get('full_name', '')[:50],
                    'stars': item.get('stargazers_count', 0),
                    'desc': item.get('description', 'N/A')[:120] if item.get('description') else 'N/A',
                    'url': item.get('html_url', '')
                }
                repos.append(repo)
            return repos
    except Exception as e:
        print(f"⚠️ 获取热门项目出错: {str(e)[:100]}")
    return []

def get_openclaw_skills():
    """获取 OpenClaw 相关的 Skills"""
    try:
        params = {
            'q': 'skill stars:>1000',
            'sort': 'stars',
            'order': 'desc',
            'per_page': 5
        }
        headers = {'User-Agent': 'Daily-GitHub-Digest'}
        
        resp = requests.get(GITHUB_API, params=params, headers=headers, timeout=10, verify=False)
        
        if resp.status_code == 200:
            data = resp.json()
            skills = []
            for item in data.get('items', [])[:5]:
                skill = {
                    'name': item.get('full_name', '')[:50],
                    'stars': item.get('stargazers_count', 0),
                    'desc': item.get('description', 'N/A')[:120] if item.get('description') else 'N/A',
                    'url': item.get('html_url', '')
                }
                skills.append(skill)
            return skills
    except Exception as e:
        print(f"⚠️ 获取 Skills 出错: {str(e)[:100]}")
    return []

def format_html_email(trending_repos, skills):
    """格式化为 HTML 邮件"""
    today = datetime.now().strftime("%Y年%m月%d日")
    
    html = f"""
    <html>
    <head>
        <meta charset="utf-8">
        <style>
            body {{ font-family: Arial, sans-serif; background-color: #f5f5f5; }}
            .container {{ max-width: 800px; margin: 0 auto; background-color: #fff; padding: 20px; }}
            .header {{ color: #333; border-bottom: 3px solid #2196F3; padding-bottom: 10px; margin-bottom: 20px; }}
            .section {{ margin-bottom: 25px; }}
            .section-title {{ color: #2196F3; font-size: 18px; font-weight: bold; margin-bottom: 15px; }}
            .item {{ background-color: #f9f9f9; border-left: 4px solid #2196F3; padding: 12px; margin-bottom: 10px; border-radius: 4px; }}
            .item-name {{ font-weight: bold; color: #0366d6; word-break: break-word; }}
            .item-stars {{ color: #999; font-size: 12px; }}
            .item-desc {{ color: #555; margin-top: 5px; font-size: 13px; }}
            .item-link {{ display: inline-block; margin-top: 5px; }}
            a {{ color: #0366d6; text-decoration: none; }}
            a:hover {{ text-decoration: underline; }}
            .footer {{ text-align: center; color: #999; font-size: 12px; margin-top: 30px; padding-top: 15px; border-top: 1px solid #ddd; }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h2>📊 GitHub 每日速报</h2>
                <p style="color: #999; margin: 5px 0 0 0;">{today}</p>
            </div>
            
            <div class="section">
                <div class="section-title">🔥 今日热门项目 Top 8</div>
    """
    
    if trending_repos:
        for i, repo in enumerate(trending_repos, 1):
            html += f"""
                <div class="item">
                    <div class="item-name">{i}. {repo['name']}</div>
                    <div class="item-stars">⭐ {repo['stars']:,} stars</div>
                    <div class="item-desc">{repo['desc']}</div>
                    <div class="item-link"><a href="{repo['url']}">查看项目 →</a></div>
                </div>
            """
    else:
        html += '<div class="item"><p>暂无数据</p></div>'
    
    html += """
            </div>
            
            <div class="section">
                <div class="section-title">✨ 热门 Skills 分享</div>
    """
    
    if skills:
        for i, skill in enumerate(skills, 1):
            html += f"""
                <div class="item">
                    <div class="item-name">{i}. {skill['name']}</div>
                    <div class="item-stars">⭐ {skill['stars']:,} stars</div>
                    <div class="item-desc">{skill['desc']}</div>
                    <div class="item-link"><a href="{skill['url']}">查看 Skill →</a></div>
                </div>
            """
    else:
        html += '<div class="item"><p>暂无数据</p></div>'
    
    html += """
            </div>
            
            <div class="footer">
                <p>💡 这是一份自动生成的每日 GitHub 信息摘要</p>
                <p>由 GitHub Actions 驱动 ⚡</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return html

def send_email(html_content):
    """发送邮件"""
    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f"📊 GitHub 每日速报 - {datetime.now().strftime('%Y年%m月%d日')}"
        msg['From'] = SENDER_EMAIL
        msg['To'] = RECIPIENT_EMAIL
        
        html_part = MIMEText(html_content, 'html', 'utf-8')
        msg.attach(html_part)
        
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.send_message(msg)
        
        print(f"✅ 邮件成功发送到 {RECIPIENT_EMAIL}")
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"❌ 邮箱认证失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 发送邮件失败: {e}")
        return False

def main():
    """主函数"""
    print(f"🚀 开始获取 GitHub 信息... ({datetime.now().strftime('%Y-%m-%d %H:%M:%S')})")
    
    trending = get_trending_repos()
    skills = get_openclaw_skills()
    
    if not trending and not skills:
        print("❌ 无法获取任何数据")
        return False
    
    print(f"✅ 获取到 {len(trending)} 个热门项目")
    print(f"✅ 获取到 {len(skills)} 个 Skills")
    
    html = format_html_email(trending, skills)
    
    if send_email(html):
        print("✅ 任务完成！")
        return True
    else:
        print("❌ 任务失败")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
