# GitHub Daily Digest 📊

自动发送每日 GitHub 热门项目和 Skills 精选邮件。

## 功能特性

- 🔥 每日自动抓取 GitHub 热门项目 (Top 8)
- ✨ 精选推荐热门 Skills
- 📧 发送美观的 HTML 邮件
- ☁️ 完全云端运行（GitHub Actions）
- ⏰ 支持自定义运行时间

## 快速开始

### 前置条件

- GitHub 账户
- QQ 邮箱（或其他支持 SMTP 的邮箱）

### 配置步骤

1. **克隆或 Fork 本仓库**

2. **创建 GitHub Secrets**
   - 进入 Settings → Secrets and variables → Actions
   - 添加以下 secrets:
     - `SENDER_EMAIL`: 你的邮箱地址
     - `SENDER_PASSWORD`: 邮箱授权码
     - `RECIPIENT_EMAIL`: 接收者邮箱地址

3. **配置完成！**
   - 默认每天 08:30 (北京时间) 自动运行
   - 或在 Actions 页面手动运行

## QQ 邮箱授权码获取

1. 登录 https://mail.qq.com
2. 设置 → 账户 → POP3/IMAP/SMTP 服务
3. 点击"生成授权码"
4. 获得 16 位密码

## 邮件内容

- **热门项目**: GitHub 最受欢迎的开源项目
- **热门 Skills**: 精选的 AI Skills 工具和框架
- **实时链接**: 点击可直接查看项目详情

## 修改运行时间

编辑 `.github/workflows/daily-digest.yml`:

```yaml
- cron: '30 0 * * *'  # 修改这行
```

Cron 表达式格式: `分钟 小时 日期 月份 周几`

常见时间:
- `0 8 * * *` = 每天 08:00 UTC (16:00 Beijing)
- `30 0 * * *` = 每天 00:30 UTC (08:30 Beijing) ← 默认
- `0 22 * * *` = 每天 22:00 UTC (06:00 Beijing, 次日)

## 手动运行

进入 Actions → Daily GitHub Digest → Run workflow

## 常见问题

### 邮件为什么没能发送?

检查以下几点:
- [ ] Secrets 配置是否正确
- [ ] QQ 邮箱授权码是否准确
- [ ] 邮箱是否启用了 SMTP 服务

### 如何查看运行日志?

进入 Actions → 选择最近运行的 workflow → 查看详细输出

### 支持其他邮箱吗?

支持！修改 `.github/workflows/daily-digest.yml` 中的 `SMTP_SERVER` 和 `SMTP_PORT`:

- Gmail: `smtp.gmail.com:587`
- 163: `smtp.163.com:587`
- Outlook: `smtp.outlook.com:587`

## 许可证

MIT License

---

💡 Created for keeping up with the latest on GitHub
