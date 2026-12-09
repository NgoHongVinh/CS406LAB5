
import streamlit as st
import numpy as np
from PIL import Image
from ultralytics import YOLO

st.set_page_config(page_title="Mask Detection", page_icon="😷", layout="wide")

@st.cache_resource
def load_model():
    return YOLO("best.pt")

model = load_model()

st.title("Hệ thống nhận diện đeo khẩu trang")
st.write("Sử dụng mô hình YOLOv8n để phát hiện người đeo khẩu trang và không đeo khẩu trang.")

uploaded_file = st.file_uploader(
    "Tải ảnh lên",
    type=["jpg", "jpeg", "png"]
)

conf = st.slider("Confidence Threshold", 0.0, 1.0, 0.25, 0.05)

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Ảnh đầu vào")
        st.image(image, use_container_width=True)

    if st.button("Nhận diện", type="primary"):
        results = model.predict(
            source=image,
            conf=conf,
            imgsz=640,
            verbose=False
        )

        result = results[0]
        annotated = result.plot()
        annotated = Image.fromarray(annotated[..., ::-1])

        with col2:
            st.subheader("Kết quả nhận diện")
            st.image(annotated, use_container_width=True)

        st.subheader("Thông tin phát hiện")

        if len(result.boxes) > 0:
            for box in result.boxes:
                cls_id = int(box.cls.item())
                score = float(box.conf.item())
                class_name = result.names[cls_id]

                st.write(
                    f"**{class_name}** — Confidence: {score:.2%}"
                )

            st.success(f"Tổng số đối tượng phát hiện: {len(result.boxes)}")
        else:
            st.warning("Không phát hiện đối tượng nào.")
