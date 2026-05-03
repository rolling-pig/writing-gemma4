FROM python:3.10-slim

# 시스템 의존성 설치
RUN apt-get update && apt-get install -y \
    curl \
    git \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Ollama 설치
RUN curl -fsSL https://ollama.com/install.sh | sh

# 사용자 권한 설정 (HF Spaces 보안 규칙 준수)
RUN useradd -m -u 1000 user
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

WORKDIR $HOME/app

# 파이썬 라이브러리 설치
COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt huggingface_hub

# 모든 코드 복사
COPY --chown=user . .

# 실행 권한 부여
RUN chmod +x start.sh

# 7860 포트는 HF Spaces의 기본 포트입니다.
EXPOSE 7860

CMD ["./start.sh"]
