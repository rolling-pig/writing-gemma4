import gradio as gr
import requests
import json
import os

OLLAMA_URL = "http://localhost:11434/api/generate"
# start.sh에서 생성한 모델 이름과 일치해야 합니다.
MODEL_NAME = "gemma4:e2b" 

def generate_response(prompt, system_prompt, history):
    # 대화 맥락 유지
    full_prompt = f"System: {system_prompt}\n\n"
    for human, assistant in history:
        full_prompt += f"User: {human}\nAssistant: {assistant}\n"
    full_prompt += f"User: {prompt}\nAssistant:"

    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": True,
        "options": {
            "num_predict": 2048 # 소설 분량을 위해 길게 설정
        }
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, stream=True)
        partial_message = ""
        for line in response.iter_lines():
            if line:
                chunk = json.loads(line)
                if "response" in chunk:
                    partial_message += chunk["response"]
                    yield partial_message
    except Exception as e:
        yield f"⚠️ 서버 연결 오류: {str(e)}\nOllama가 아직 준비되지 않았을 수 있습니다. 잠시 후 다시 시도해 주세요."

# 프리미엄 다크 테마 CSS
custom_css = """
footer {visibility: hidden}
.gradio-container {
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    color: #e0e0e0 !important;
}
.chatbot .message.user { background-color: #4a4e69 !important; border-radius: 15px 15px 0 15px !important; }
.chatbot .message.bot { background-color: #22223b !important; border-radius: 15px 15px 15px 0 !important; }
input, textarea { background-color: #1a1a2e !important; color: white !important; border: 1px solid #4a4e69 !important; }
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Soft(primary_hue="indigo", secondary_hue="slate")) as demo:
    gr.Markdown("# 🖋️ Gemma 4 Novel Writing Studio")
    gr.Markdown("Hugging Face에서 실행되는 소설 집필 전용 AI 데모입니다.")
    
    with gr.Row():
        with gr.Column(scale=4):
            chatbot = gr.Chatbot(height=650, show_label=False)
            with gr.Row():
                msg = gr.Textbox(
                    show_label=False,
                    placeholder="소설의 다음 장면을 입력하거나 설정을 질문하세요...",
                    scale=9
                )
                submit = gr.Button("집필 시작", variant="primary", scale=1)
        
        with gr.Column(scale=1):
            gr.Markdown("### 📜 작가 설정")
            system_msg = gr.Textbox(
                label="페르소나 설정",
                value="당신은 한국 최고의 웹소설 작가입니다. 독자들을 매료시키는 수려한 문체와 탄탄한 서사, 통쾌한 사이다 전개를 전문으로 합니다.",
                lines=8
            )
            gr.Markdown("---")
            clear = gr.Button("🧹 대화 기록 삭제")

    def user(user_message, history):
        return "", history + [[user_message, None]]

    def bot(system_prompt, history):
        user_message = history[-1][0]
        bot_message_generator = generate_response(user_message, system_prompt, history[:-1])
        history[-1][1] = ""
        for chunk in bot_message_generator:
            history[-1][1] = chunk
            yield history

    msg.submit(user, [msg, chatbot], [msg, chatbot], queue=False).then(
        bot, [system_msg, chatbot], chatbot
    )
    submit.click(user, [msg, chatbot], [msg, chatbot], queue=False).then(
        bot, [system_msg, chatbot], chatbot
    )
    clear.click(lambda: None, None, chatbot, queue=False)

if __name__ == "__main__":
    # Hugging Face Spaces는 반드시 0.0.0.0:7860으로 열어야 합니다.
    demo.queue().launch(server_name="0.0.0.0", server_port=7860)
