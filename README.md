# Hugging Face Space Demo Setup Guide

이 폴더는 **Ollama + Gemma** 모델을 Hugging Face Spaces에서 데모로 실행하기 위한 설정 파일들을 포함하고 있습니다.

## 🚀 설정 방법

1. **Hugging Face Space 생성**:
   - Hugging Face에 로그인 후 [New Space](https://huggingface.co/new-space)를 클릭합니다.
   - **SDK** 선택 시 반드시 **Docker**를 선택하세요.
   - **Template**은 `Blank`로 두셔도 됩니다.

2. **파일 업로드**:
   - 이 `hf_demo` 폴더 안에 있는 모든 파일(`Dockerfile`, `app.py`, `requirements.txt`, `start.sh`)을 생성한 Space의 Files 탭에 업로드하거나, git을 통해 push하세요.

3. **모델 설정 (중요)**:
   - 현재 `start.sh`와 `app.py`는 `gemma2:2b` 모델을 사용하도록 설정되어 있습니다. (Hugging Face 무료 티어에서 가장 안정적입니다.)
   - 만약 사용자님의 `gemma4:e2b` 모델을 사용하고 싶다면:
     - **Ollama Hub에 등록된 경우**: `start.sh`의 `ollama pull` 부분과 `app.py`의 `MODEL_NAME`을 수정하세요.
     - **로컬 전용인 경우**: 모델 파일을 Docker 이미지에 포함해야 합니다. (이 경우 설정이 더 복잡해지므로, 가급적 Ollama Hub에 모델을 push하는 것을 추천합니다.)

## 🛠️ 파일 설명

- **Dockerfile**: Ollama 서버와 파이썬 환경을 구축합니다.
- **app.py**: Gradio 기반의 프리미엄 채팅 UI입니다.
- **start.sh**: Ollama 서비스를 시작하고 모델을 다운로드한 뒤 앱을 실행합니다.
- **requirements.txt**: 필요한 라이브러리 목록입니다.

## 💡 팁
- Hugging Face 무료 티어(CPU)는 속도가 느릴 수 있습니다. 더 빠른 성능을 원하시면 Space 설정에서 `T4 Small` (GPU) 이상의 하드웨어를 선택하세요.
- `app.py`의 CSS를 수정하여 디자인을 더욱 커스텀할 수 있습니다.
