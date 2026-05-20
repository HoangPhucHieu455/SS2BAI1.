print("____ EMERGENCY TRIAGE SYSTEM _____")
heart_rate =int(input("Enter patient 's heart rate (bpm): "))

#Hệ thống phân loại ưu tiên 
if heart_rate >120:
    print("Priority : RED Critical condition ! Immediate action required. ")
elif heart_rate >100 :
    print("Priority : YELLOW Abnormal .Monitor closely .")
elif heart_rate < 60 :
    print ("Priority : BLUE - Bradycardia . Required ultrasound .")
else :
    print ("Priority :GREEN - stable >Please wait in the lobby ." )
print ("Triage process completed ")

#do code đọc từ  trên xuống dưới nên khi vào điều kiện đúng lắp tưc dừng va ko chạy tiếp 
''' vì vậy nên check điều kiện lớn nhất ở ngoài rồi giảm dần'''