# Warp2Api_Plus Docker 部署指南

## 📦 服务器部署完整教程

### 前置要求

- **操作系统**: Linux (推荐 Ubuntu 20.04+, CentOS 7+, Debian 10+)
- **配置**: 最低 1核2G 内存, 推荐 2核4G
- **Docker**: 20.10+ 版本
- **Docker Compose**: 1.29+ 版本
- **开放端口**: 8000, 8010, 8019

---

## 🚀 快速部署 (5分钟上线)

### 步骤1: 安装 Docker 和 Docker Compose

#### Ubuntu/Debian 系统:

```bash
# 更新包索引
sudo apt-get update

# 安装必要的依赖
sudo apt-get install -y ca-certificates curl gnupg lsb-release

# 添加 Docker 官方 GPG 密钥
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg

# 设置 Docker 仓库
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 安装 Docker Engine
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# 启动 Docker
sudo systemctl start docker
sudo systemctl enable docker

# 验证安装
docker --version
docker compose version
```

#### CentOS/RHEL 系统:

```bash
# 卸载旧版本
sudo yum remove -y docker docker-client docker-client-latest docker-common \
  docker-latest docker-latest-logrotate docker-logrotate docker-engine

# 安装依赖
sudo yum install -y yum-utils

# 添加 Docker 仓库
sudo yum-config-manager --add-repo https://download.docker.com/linux/centos/docker-ce.repo

# 安装 Docker
sudo yum install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin

# 启动 Docker
sudo systemctl start docker
sudo systemctl enable docker

# 验证安装
docker --version
docker compose version
```

### 步骤2: 下载项目

```bash
# 克隆项目到服务器
cd /opt
sudo git clone https://github.com/xzzvsxd/Warp2Api_Plus.git
cd Warp2Api_Plus

# 或者使用 wget 下载
wget https://github.com/xzzvsxd/Warp2Api_Plus/archive/refs/heads/main.zip
unzip main.zip
cd Warp2Api_Plus-main
```

### 步骤3: 配置环境变量

```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑配置文件 (使用 nano 或 vim)
nano .env
```

**重要配置项说明:**

```bash
# 代理配置 (如果需要)
PROXY_URL=http://your-proxy-server:port

# 目标账号数 (根据需求调整)
TARGET_ACCOUNTS=10000

# 并发注册数 (根据服务器性能调整)
MAX_CONCURRENT_REGISTER=100

# 账号池大小
MIN_POOL_SIZE=5
MAX_POOL_SIZE=50
```

### 步骤4: 构建并启动服务

```bash
# 构建 Docker 镜像
sudo docker compose build

# 启动所有服务 (后台运行)
sudo docker compose up -d

# 查看实时日志
sudo docker compose logs -f

# 按 Ctrl+C 退出日志查看 (不会停止服务)
```

### 步骤5: 验证部署

```bash
# 检查容器状态 (应该显示 healthy)
sudo docker compose ps

# 健康检查
curl http://localhost:8000/healthz
# 预期输出: {"status":"healthy"}

# 检查服务端口
sudo netstat -tulpn | grep -E "8000|8010|8019"
```

---

## 🔧 生产环境优化配置

### 1. 设置防火墙规则

```bash
# Ubuntu/Debian (ufw)
sudo ufw allow 8000/tcp
sudo ufw allow 8010/tcp
sudo ufw allow 8019/tcp
sudo ufw reload

# CentOS/RHEL (firewalld)
sudo firewall-cmd --permanent --add-port=8000/tcp
sudo firewall-cmd --permanent --add-port=8010/tcp
sudo firewall-cmd --permanent --add-port=8019/tcp
sudo firewall-cmd --reload
```

### 2. 配置 Nginx 反向代理 (推荐)

```bash
# 安装 Nginx
sudo apt-get install -y nginx  # Ubuntu/Debian
# 或
sudo yum install -y nginx      # CentOS/RHEL

# 创建 Nginx 配置
sudo nano /etc/nginx/sites-available/warp2api
```

**Nginx 配置内容:**

```nginx
# OpenAI 兼容 API
server {
    listen 80;
    server_name api.yourdomain.com;
    
    location / {
        proxy_pass http://127.0.0.1:8010;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        
        # SSE 支持
        proxy_buffering off;
        proxy_cache off;
    }
}

# 账号池服务 (内部访问)
server {
    listen 127.0.0.1:8019;
    server_name localhost;
    
    location / {
        proxy_pass http://127.0.0.1:8019;
        allow 127.0.0.1;
        deny all;
    }
}
```

```bash
# 启用配置
sudo ln -s /etc/nginx/sites-available/warp2api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 3. 配置 SSL 证书 (Let's Encrypt)

```bash
# 安装 Certbot
sudo apt-get install -y certbot python3-certbot-nginx

# 获取 SSL 证书
sudo certbot --nginx -d api.yourdomain.com

# 自动续期
sudo certbot renew --dry-run
```

### 4. 资源限制配置

编辑 `docker-compose.yml`, 添加资源限制:

```yaml
services:
  warp2api:
    # ... 其他配置 ...
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          cpus: '1'
          memory: 2G
```

### 5. 日志轮转

```bash
# 创建日志轮转配置
sudo nano /etc/logrotate.d/warp2api
```

**日志轮转配置:**

```
/opt/Warp2Api_Plus/logs/*.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
    create 0644 root root
}
```

---

## 📊 监控和管理

### 查看服务状态

```bash
# 查看容器状态
sudo docker compose ps

# 查看资源占用
sudo docker stats warp2api_plus

# 查看最近100行日志
sudo docker compose logs --tail=100

# 实时查看日志
sudo docker compose logs -f

# 查看特定服务日志
sudo docker compose logs -f warp2api
```

### 服务管理命令

```bash
# 启动服务
sudo docker compose up -d

# 停止服务
sudo docker compose down

# 重启服务
sudo docker compose restart

# 重新构建并重启
sudo docker compose up -d --build

# 进入容器终端
sudo docker compose exec warp2api bash
```

### 数据库管理

```bash
# 备份数据库
sudo cp warp_accounts.db warp_accounts.db.backup-$(date +%Y%m%d)

# 查看数据库账号数
sudo docker compose exec warp2api sqlite3 /app/warp_accounts.db \
  "SELECT COUNT(*) FROM accounts WHERE status='active';"

# 清理过期账号
sudo docker compose exec warp2api sqlite3 /app/warp_accounts.db \
  "DELETE FROM accounts WHERE status='expired';"
```

---

## 🔄 更新和维护

### 更新服务

```bash
# 进入项目目录
cd /opt/Warp2Api_Plus

# 拉取最新代码
sudo git pull origin main

# 停止当前服务
sudo docker compose down

# 重新构建镜像
sudo docker compose build --no-cache

# 启动服务
sudo docker compose up -d

# 验证更新
sudo docker compose logs -f
```

### 定期维护

```bash
# 创建定期备份脚本
sudo nano /opt/backup-warp2api.sh
```

**备份脚本内容:**

```bash
#!/bin/bash
BACKUP_DIR="/opt/warp2api-backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
cd /opt/Warp2Api_Plus

# 备份数据库
cp warp_accounts.db "$BACKUP_DIR/warp_accounts_$TIMESTAMP.db"

# 保留最近7天的备份
find $BACKUP_DIR -name "warp_accounts_*.db" -mtime +7 -delete

echo "Backup completed: $TIMESTAMP"
```

```bash
# 添加执行权限
sudo chmod +x /opt/backup-warp2api.sh

# 添加到 crontab (每天凌晨2点备份)
echo "0 2 * * * /opt/backup-warp2api.sh >> /var/log/warp2api-backup.log 2>&1" | sudo crontab -
```

---

## 🐛 故障排查

### 常见问题

#### 1. 容器启动失败

```bash
# 查看详细错误信息
sudo docker compose logs warp2api

# 检查端口占用
sudo netstat -tulpn | grep -E "8000|8010|8019"

# 如果端口被占用,杀掉占用进程
sudo kill -9 $(sudo lsof -t -i:8000)
```

#### 2. Bridge Server 连接错误

**错误信息**: `Bridge server not ready at http://127.0.0.1:8000/healthz`

**解决方案**: 这个问题已在最新版本修复,如果仍然遇到:

```bash
# 重启服务
sudo docker compose restart

# 如果仍未解决,重新构建
sudo docker compose down
sudo docker compose build --no-cache
sudo docker compose up -d
```

#### 3. 数据库权限问题

```bash
# 修改数据库文件权限
sudo chmod 666 warp_accounts.db

# 如果数据库损坏,删除并重新初始化
sudo docker compose down
sudo rm warp_accounts.db
sudo docker compose up -d
```

#### 4. 内存不足

```bash
# 查看系统内存
free -h

# 清理 Docker 缓存
sudo docker system prune -a

# 重启服务
sudo docker compose restart
```

#### 5. 网络连接问题

```bash
# 检查 Docker 网络
sudo docker network inspect warp2api_plus_warp_network

# 重建网络
sudo docker compose down
sudo docker network rm warp2api_plus_warp_network
sudo docker compose up -d
```

#### 6. 配置不生效

如果修改配置后不生效:

```bash
# 确保重新构建镜像
sudo docker compose down
sudo docker compose build --no-cache
sudo docker compose up -d
```

---

## 可用端口

- **8000**: Protobuf 主服务
- **8010**: OpenAI 兼容服务
- **8019**: 账号池服务

## 数据持久化

Docker Compose 配置了以下卷挂载:

- `./warp_accounts.db` → `/app/warp_accounts.db` (账号数据库)
- `./logs` → `/app/logs` (日志文件)
- `./config.py` → `/app/config.py` (配置文件)

## 代理配置

如需使用本地代理,在 `docker-compose.yml` 中取消注释代理配置:

```yaml
environment:
  - PROXY_URL=http://host.docker.internal:7890
```

---

## 🔒 安全建议

1. **修改默认端口**: 在 `docker-compose.yml` 中修改暴露的端口
2. **设置防火墙**: 仅允许必要的IP访问
3. **使用 Nginx**: 配置反向代理和速率限制
4. **定期更新**: 定期拉取最新代码和重建镜像
5. **监控日志**: 定期检查日志文件,发现异常及时处理
6. **备份数据**: 每日自动备份数据库文件

---

## 📈 性能优化

### 1. 调整并发数

根据服务器配置调整 `.env` 文件:

```bash
# 1核2G: 降低并发
MAX_CONCURRENT_REGISTER=20

# 2核4G: 适中并发
MAX_CONCURRENT_REGISTER=50

# 4核8G+: 高并发
MAX_CONCURRENT_REGISTER=100
```

### 2. 数据库优化

```bash
# 定期优化数据库
sudo docker compose exec warp2api sqlite3 /app/warp_accounts.db "VACUUM;"

# 重建索引
sudo docker compose exec warp2api sqlite3 /app/warp_accounts.db "REINDEX;"
```

### 3. 配置代理

如果注册速度慢,配置高质量代理:

```bash
# 在 .env 文件中设置
PROXY_URL=http://your-fast-proxy:port
```

---

## API 使用示例

### Protobuf 编码

```bash
curl -X POST http://localhost:8000/api/encode \
  -H "Content-Type: application/json" \
  -d '{
    "json_data": {"message": "test"},
    "message_type": "RequestMessage"
  }'
```

### OpenAI 兼容接口

```bash
curl -X POST http://localhost:8010/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-token" \
  -d '{
    "model": "gpt-4",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

### 账号池状态

```bash
curl http://localhost:8019/status
```

---

## 📞 支持与反馈

如遇到问题,请查看:

1. 容器日志: `docker compose logs -f`
2. 应用日志: `./logs/warp_server.log`
3. 项目文档: [GitHub](https://github.com/ztlovelsw/warp2api)

## 常见部署场景

### 场景1: 小型个人服务器 (1核2G)

```bash
# 修改 .env
TARGET_ACCOUNTS=100
MAX_CONCURRENT_REGISTER=10
MIN_POOL_SIZE=3
MAX_POOL_SIZE=10
```

### 场景2: 中型服务器 (2核4G)

```bash
# 修改 .env
TARGET_ACCOUNTS=1000
MAX_CONCURRENT_REGISTER=50
MIN_POOL_SIZE=5
MAX_POOL_SIZE=50
```

### 场景3: 大型服务器 (4核8G+)

```bash
# 修改 .env
TARGET_ACCOUNTS=10000
MAX_CONCURRENT_REGISTER=100
MIN_POOL_SIZE=10
MAX_POOL_SIZE=100
```

---

## 系统要求总结

| 配置级别 | CPU | 内存 | 磁盘 | 目标账号数 | 并发数 |
|---------|-----|------|------|-----------|--------|
| 最低    | 1核 | 2G   | 10G  | 100       | 10     |
| 推荐    | 2核 | 4G   | 20G  | 1000      | 50     |
| 高性能  | 4核 | 8G   | 50G  | 10000     | 100    |

---

**祝您部署顺利! 🎉**