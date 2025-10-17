# Warp2Api_Plus Docker 镜像
FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    curl \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装Python依赖
RUN pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir grpcio-tools grpcio && \
    pip install --no-cache-dir httpx[http2] && \
    pip install --no-cache-dir requests && \
    pip list && \
    echo "验证关键包安装..." && \
    python -c "import grpc_tools; print('✅ grpc_tools 已安装')" && \
    python -c "import requests; print('✅ requests 已安装')" && \
    python -c "import h2; print('✅ h2 已安装')"

# 复制项目文件
COPY . .

# 创建必要的目录
RUN mkdir -p logs proto static

# 暴露端口
# 8000: Protobuf主服务
# 8010: OpenAI兼容服务
# 8019: 账号池服务
EXPOSE 8000 8010 8019

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/healthz || exit 1

# 默认启动所有服务
CMD ["python", "main.py", "all"]