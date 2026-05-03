#!/bin/bash

# 1. Ollama 서비스 배경 실행
ollama serve &
echo "Ollama 서버를 시작합니다..."
sleep 10

# 2. 허깅페이스에서 모델 다운로드
# 소설 집필에 특화된 Gemma 4 e2b LitLit 모델을 기본으로 설정합니다.
MODEL_REPO="mradermacher/Gemma4-LitLit-e2b-GGUF"
MODEL_FILE="Gemma4-LitLit-e2b.Q4_K_M.gguf"

echo "Hugging Face에서 모델 다운로드 중: $MODEL_REPO..."
huggingface-cli download $MODEL_REPO $MODEL_FILE --local-dir . --local-dir-use-symlinks False

# 3. Ollama 모델 생성 및 설정
echo "Ollama 모델 'gemma4:e2b'를 생성 중..."
echo "FROM ./$MODEL_FILE" > Modelfile
# 소설 집필용 창의성 파라미터 추가
echo "PARAMETER temperature 0.8" >> Modelfile
echo "PARAMETER top_p 0.9" >> Modelfile
echo "PARAMETER repeat_penalty 1.1" >> Modelfile

ollama create gemma4:e2b -f Modelfile

# 4. 파이썬 데모 앱 실행
echo "Gradio 데모 앱을 시작합니다!"
python app.py
