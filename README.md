# Student Manager — DevOps Lab 5

**Version 1.0.0**

## Sinh viên
- Dương Việt Nam — DTC235180127.
- Hình thức: cá nhân, tài khoản GitHub `mangnoud` mô phỏng hai vai trò Dev A/Dev B.

## Tính năng
- Quản lý thông tin sinh viên: mã, họ tên, tuổi, khóa.
- Thêm sinh viên mới và kiểm tra mã trùng.
- Tìm sinh viên theo tên hoặc mã, không phân biệt hoa thường.

## Mã nguồn và Pull Request
- [Repository](https://github.com/mangnoud/devops-lab5-student-manager-solo)
- [PR #1 — Thêm sinh viên, đã merge](https://github.com/mangnoud/devops-lab5-student-manager-solo/pull/1)
- [PR #2 — Tìm sinh viên, đã merge](https://github.com/mangnoud/devops-lab5-student-manager-solo/pull/2)

## Cài đặt và chạy
Yêu cầu Python 3 và Git. Mã nguồn được lưu trên repository; ZIP nộp bài chỉ chứa README, .gitignore và ảnh theo cấu trúc đề.

```powershell
git clone https://github.com/mangnoud/devops-lab5-student-manager-solo.git
cd devops-lab5-student-manager-solo
python -X utf8 src/main.py
```

Kết quả: 4 sinh viên; tìm từ khóa `Van` có 2 kết quả. Đã chạy thành công 9 kiểm thử chức năng.

## Công nghệ
Python 3, Git, GitHub; các nhánh main, develop và feature/*.

## Minh chứng nộp bài
| File | Nội dung |
|---|---|
| screenshots/01-git-log.png | Lịch sử Git |
| screenshots/02-git-branch.png | Danh sách nhánh |
| screenshots/03-pr-add-student.png | PR thêm sinh viên đã merge |
| screenshots/04-pr-search-student.png | PR tìm sinh viên đã merge |
| screenshots/06-merge-conflict.png | Conflict README được tái hiện thật |
| screenshots/07-conflict-resolved.png | Kết quả giải quyết conflict |
| screenshots/08-final-output.png | Kết quả chạy chương trình |

## Phạm vi bài cá nhân
Không có `05-code-review.png` vì chưa có review chéo của người thứ hai. Hai PR do cùng tài khoản tạo và merge, không có approval chéo.

Ảnh 03/04 chụp trực tiếp GitHub. Các ảnh còn lại hiển thị lệnh và đầu ra thực tế trên nền đen bằng trang HTML, không phải ảnh cửa sổ terminal/VS Code. Ảnh 06/07 tái hiện conflict từ các nhánh thật trong bản clone riêng; ảnh 06 chưa đúng yêu cầu giao diện VS Code của đề.
