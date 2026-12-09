# CS406.R12 Lab 5
Sinh viên thực hiện: Ngô Hồng Vinh - 24522016 
# YOLOv8n Mask Detection

Ứng dụng demo nhận diện tình trạng đeo khẩu trang sử dụng mô hình YOLOv8n đã huấn luyện, hỗ trợ nhận diện trên ảnh đầu vào và hiển thị Bounding Box, nhãn dự đoán cùng Confidence Score.

## Installation

```bash
conda create -n yolov8-demo python=3.10 -y
conda activate yolov8-demo
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Training

### 1. Prepare Dataset

Đặt dữ liệu ảnh và annotation theo cấu trúc:

```text
dataset/
├── images/
├── labels/
```

### 2. Convert Labels

Chạy `label_convert.py` để chuyển annotation từ định dạng Pascal VOC (XML) sang định dạng YOLO (TXT):

```bash
python label_convert.py
```

### 3. Split Dataset

Chạy `data_split.py` để chia dữ liệu thành ba tập Train, Validation và Test theo tỷ lệ 6:2:2:

```bash
python data_split.py
```

### 4. Train Model

Mở notebook `cs406.ipynb` bằng Google Colab, kết nối Google Drive, cập nhật đường dẫn `DATA_YAML` tương ứng với dataset và chạy lần lượt các cell để huấn luyện, đánh giá và kiểm thử mô hình.

### 5. Output

Trọng số tốt nhất được lưu tại:

```text
runs/mask_head_finetune/weights/best.pt
```

## Project Structure

```text
CS406LAB5/
├── app.py
├── requirements.txt
├── best.pt
├── cs406.ipynb
├── label_convert.py
└── data_split.py
```

Note: Em đã tải trọng số mô hình lên ở best.pt. 
