# phân tích lỗi : lỗi do chưa sắp xếp theo thứ tự ưu tiên của từng mức độ nguy hiểm
# khiên cho kết quả dẫn đến sai sót





print('---EMERGENCY  TRIAGE SYSTEM---')
heart_rate = int(input('Enter patient`s heart rate : '))

# Hệ thống phân loại sự ưu tiên 

if heart_rate > 120 :
    print ('Mức độ: Đỏ (RED) — Nguy kịch, cấp cứu ngay');
elif heart_rate >100 :
    print ('Mức độ: Đỏ (RED) — Nguy kịch, cấp cứu ngay');
elif heart_rate <60 :
    print ('Mức độ: Xanh dương (BLUE) — Nhịp tim chậm, cần kiểm tra thêm');
else :
    print ('Mức độ: Xanh lá (GREEN) — Ổn định, chờ theo thứ tự');

    print ('Triage process completed');