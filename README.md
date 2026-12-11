# Student Manager — Lab 5 cá nhân

Sinh viên: Dương Việt Nam — DTC235180127.

Một tài khoản mangnoud mô phỏng Dev A và Dev B; không có review chéo.

## Tính năng
- Student model: mã, họ tên, tuổi, khóa, chuyển thành dictionary.
- Thêm sinh viên và ngăn mã trùng.
- Tìm một phần tên/mã, không phân biệt hoa thường.
- Demo: 4 sinh viên; tìm Van có 2 kết quả. Dữ liệu lưu trong bộ nhớ.

## Chạy và kiểm thử
Python 3, không cần thư viện ngoài.

```powershell
git clone https://github.com/mangnoud/devops-lab5-student-manager-solo.git
cd devops-lab5-student-manager-solo
python -X utf8 src/main.py
python -X utf8 -m unittest discover -s tests -v
```

## Quy trình Git
main → develop → feature/add-student và feature/search-student.
Hai PR được tạo và merge thật bằng tài khoản mangnoud, không có peer review.
Hai nhánh README gây conflict thật, đã giải quyết và lưu evidence/.
Các nhánh feature được giữ lại để kiểm tra bài.

## Minh chứng
- PR thêm: https://github.com/mangnoud/devops-lab5-student-manager-solo/pull/1
- PR tìm: https://github.com/mangnoud/devops-lab5-student-manager-solo/pull/2
- evidence/: đầu ra thực tế, không phải ảnh chụp.
- BAO_CAO_LAB5.md: phạm vi và giới hạn bài cá nhân.
- repository.bundle trong ZIP: phục hồi toàn bộ lịch sử Git bằng
  `git clone repository.bundle student-manager`.

Bài cá nhân mô phỏng hai vai trò, chưa đáp ứng yêu cầu review chéo của bài nhóm.
Đã thêm [8 ảnh minh chứng](screenshots/README.md): hai trang PR GitHub và sáu ảnh hiển thị kết quả lệnh thật. Không có ảnh review chéo. Ảnh conflict là trang minh chứng tái hiện, không phải giao diện VS Code.
