import gradio as gr
import os

def predict_and_export_pdf(name, age, gender, text, threshold):
    table = [["Chẩn đoán A", 85.2], ["Chẩn đoán B", 72.4]]
    conclusion = f"### Kết luận\nBệnh nhân **{name}**, {age} tuổi"
    pdf_path = None
    return table, conclusion, pdf_path

with gr.Blocks(title="Hệ thống chẩn đoán y khoa") as demo:
    gr.Markdown("# 🩺 HỆ THỐNG HỖ TRỢ CHẨN ĐOÁN")

    with gr.Row():
        patient_name = gr.Textbox(label="Họ tên bệnh nhân")
        age = gr.Number(label="Tuổi", precision=0)
        gender = gr.Dropdown(["Nam", "Nữ", "Khác"], label="Giới tính")

    diagnosis_input = gr.Textbox(label="Nội dung chẩn đoán", lines=5)
    threshold = gr.Slider(0.1, 0.9, value=0.75, label="Ngưỡng tin cậy")
    submit = gr.Button("📄 Phân tích & Xuất PDF", variant="primary")

    table = gr.Dataframe(headers=["Chẩn đoán", "Xác suất (%)"], interactive=False)
    conclusion = gr.Markdown()
    pdf_file = gr.File(label="📥 Tải PDF bệnh án")

    submit.click(
        fn=predict_and_export_pdf,
        inputs=[patient_name, age, gender, diagnosis_input, threshold],
        outputs=[table, conclusion, pdf_file]
    )

