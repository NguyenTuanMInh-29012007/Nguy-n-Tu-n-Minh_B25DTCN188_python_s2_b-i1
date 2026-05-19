# Phân tích lỗi hệ thống 
# lỗi hệ thống là đưa so sánh nhập nhịp tim > 100 trước 120 vì vậy hệ thống sẽ chạy vào cái >100 trước nhận nó luôn 
# từ đó bỏ qua điều kiện > 120 sẽ không bao giờ chạy nên khi nhập 135 nó sẽ nhận cái > 100 trước và hiển thị ra màu vàng nên màu đỏ bị bỏ qua


# sửa code
print("--- EMERGENCY TRIAGE SYSTEM ---");
heart_rate = int(input("Enter patient's heart rate (bpm): "));


# Hệ thống phân loại ưu tiên
if heart_rate > 120: 
    print("Priority: RED - Critical condition! Immediate action required");
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely");
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound");
else:
    print("Priority: GREEN - Stable. Please wait in the lobby");

print("Triage process completed");
