# Tệp âm thanh mẫu cho Phần 9: phiên âm giọng nói Whisper

Các tệp WAV này sử dụng `pyttsx3` chuyển văn bản thành giọng nói và có chủ đề xoay quanh **các sản phẩm DIY của Zava** trong bản demo Creative Writer. Các tệp được đưa vào kho lưu trữ đã tạo trên Windows bằng SAPI5.

## Tạo các mẫu

Cài đặt `pyttsx3` trong môi trường Python của bạn, sau đó chạy tập lệnh tạo từ thư mục gốc của kho lưu trữ:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Tập lệnh bỏ qua các tệp hiện có không rỗng. Để tạo lại một mẫu, trước tiên hãy di chuyển hoặc xóa tệp WAV cụ thể mà bạn muốn thay thế. Các tệp WAV mới sẽ bị Git bỏ qua; sáu mẫu hiện có được theo dõi vẫn tiếp tục được theo dõi.

## Các tệp mẫu

| Tệp | Tình huống | Thời lượng của tệp trong kho lưu trữ |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Khách hàng hỏi về **máy khoan không dây Zava ProGrip** - mô-men xoắn, thời lượng pin, hộp đựng | 23,4 giây |
| `zava-product-review.wav` | Khách hàng đánh giá **sơn nội thất Zava UltraSmooth** - độ phủ, thời gian khô, hàm lượng VOC thấp | 34,9 giây |
| `zava-support-call.wav` | Cuộc gọi hỗ trợ về **tủ dụng cụ Zava TitanLock** - chìa khóa thay thế, tấm lót ngăn kéo bổ sung | 30,6 giây |
| `zava-project-planning.wav` | Người đam mê DIY lên kế hoạch làm sàn gỗ ngoài trời ở sân sau bằng **ván sàn composite Zava EcoBoard** và đèn BrightBeam | 38,3 giây |
| `zava-workshop-setup.wav` | Hướng dẫn chi tiết về một xưởng hoàn chỉnh sử dụng **cả năm sản phẩm Zava** | 48,9 giây |
| `zava-full-project-walkthrough.wav` | Hướng dẫn chi tiết cải tạo nhà để xe dài sử dụng **tất cả sản phẩm Zava** (để thử nghiệm âm thanh dài, hãy xem [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 giây |

## Lưu ý

- Tập lệnh ưu tiên giọng tiếng Anh Mỹ hoặc giọng David đã được cài đặt; nếu không có giọng nào trong hai giọng này, tập lệnh sẽ dùng giọng đầu tiên đã cài đặt hoặc giọng mặc định của bộ máy. Tốc độ nói được đặt ở mức 160 từ mỗi phút. Thời lượng được tạo và giọng nói phụ thuộc vào nền tảng cũng như các giọng đã cài đặt.
- Tất cả tình huống đều nhắc đến các sản phẩm từ [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->