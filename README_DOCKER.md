# Warp2Api_Plus Docker 部署指南

## 快速开始

### 1. 环境准备

确保已安装 Docker 和 Docker Compose：

```bash
# 检查 Docker 版本
docker --version

# 检查 Docker Compose 版本
docker-compose --version
```

### 2. 配置环境变量

复制环境变量示例文件：

```bash
cp .env.example .env
```

根据需要编辑 `.env` 文件中的配置。

### 3. 构建并启动服务

```bash
# 构建 Docker 镜像
docker-compose build

# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f
```

### 4. 验证服务状态

```bash
# 检查容器状态
docker-compose ps

# 健康检查
curl http://localhost:8000/healthz

# 查看 API 端点
curl http://localhost:8000/
```

## 可用端口

- **8000**: Protobuf 主服务
- **8010**: OpenAI 兼容服务
- **8019**: 账号池服务

## 服务管理

### 启动服务

```bash
docker-compose up -d
```

### 停止服务

```bash
docker-compose down
```

### 重启服务

```bash
docker-compose restart
```

### 查看日志

```bash
# 查看所有日志
docker-compose logs -f

# 查看最近 100 行日志
docker-compose logs --tail=100 -f
```

### 进入容器

```bash
docker-compose exec warp2api bash
```

## 数据持久化

Docker Compose 配置了以下卷挂载：

- `./warp_accounts.db` → `/app/warp_accounts.db` (账号数据库)
- `./logs` → `/app/logs` (日志文件)
- `./config.py` → `/app/config.py` (配置文件)

## 代理配置

如需使用本地代理，在 `docker-compose.yml` 中取消注释代理配置：

```yaml
environment:
  - PROXY_URL=http://host.docker.internal:7890
```

## 单独启动特定服务

如需单独运行某个服务（调试模式）：

```bash
# 仅启动 Protobuf 主服务
docker-compose run --rm warp2api python main.py server

# 仅启动 OpenAI 兼容服务
docker-compose run --rm warp2api python main.py openai

# 仅启动账号池服务
docker-compose run --rm warp2api python main.py pool_service

# 仅启动账号维护服务
docker-compose run --rm warp2api python main.py pool_maintenance

# 仅启动注册服务
docker-compose run --rm warp2api python main.py register
```

## 故障排查

### 1. 容器无法启动

```bash
# 查看详细日志
docker-compose logs warp2api

# 检查端口占用
netstat -tulpn | grep -E "8000|8010|8019"
```

### 2. 数据库权限问题

```bash
# 修改数据库文件权限
chmod 666 warp_accounts.db
```

### 3. 网络连接问题

```bash
# 检查网络配置
docker network inspect warp2api_plus_warp_network

# 重建网络
docker-compose down
docker-compose up -d
```

### 4. 清理并重建

```bash
# 停止并删除容器
docker-compose down

# 删除镜像
docker rmi warp2api_plus_warp2api

# 重新构建
docker-compose build --no-cache

# 启动服务
docker-compose up -d
```

## 生产环境建议

1. **修改默认配置**：编辑 `config.py` 和 `.env` 文件
2. **设置资源限制**：在 `docker-compose.yml` 中添加资源限制
3. **配置日志轮转**：避免日志文件过大
4. **定期备份数据库**：备份 `warp_accounts.db`
5. **监控服务状态**：使用健康检查和监控工具

## 更新服务

```bash
# 拉取最新代码
git pull

# 重建并重启服务
docker-compose down
docker-compose build
docker-compose up -d
```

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

## 支持与反馈

如遇到问题，请查看：

1. 容器日志：`docker-compose logs -f`
2. 应用日志：`./logs/warp_server.log`
3. 项目文档：[GitHub](https://github.com/ztlovelsw/warp2api)