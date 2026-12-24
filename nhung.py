import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu 10 sinh viên
data = {
    "Họ và tên": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Hoàng Chi", "Phạm Minh Dũng", "Võ Thu Hà",
        "Đặng Ngọc Lan", "Bùi Quang Minh", "Hoàng Hải Nam", "Ngô Gia Phúc", "Lý Thùy Trang"
    ],
    "Điểm chuyên cần": [8.0, 9.0, 7.0, 9.5, 8.0, 5.0, 9.0, 7.5, 8.0, 10.0],
    "Điểm giữa kỳ":    [7.5, 8.0, 6.0, 9.0, 7.0, 4.5, 8.5, 6.5, 7.5, 9.0],
    "Điểm cuối kỳ":    [8.0, 8.5, 6.5, 9.0, 7.0, 4.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Điểm chuyên cần"]
    + 0.3 * df["Điểm giữa kỳ"]
    + 0.5 * df["Điểm cuối kỳ"]
).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, hide_index=True)

# 4. Thống kê lớp
st.subheader("2. Thống kê kết quả lớp")
diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)}")

st.write(f"- **Sinh viên điểm cao nhất:** {sv_cao_nhat['Họ và tên']} ({sv_cao_nhat['Tong_ket']} điểm)")
st.write(f"- **Sinh viên điểm thấp nhất:** {sv_thap_nhat['Họ và tên']} ({sv_thap_nhat['Tong_ket']} điểm)")

# 5. Chọn sinh viên xem chi tiết
st.subheader("3. Tra cứu điểm theo sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv["Điểm chuyên cần"])
c2.metric("Giữa kỳ", sv["Điểm giữa kỳ"])
c3.metric("Cuối kỳ", sv["Điểm cuối kỳ"])
c4.metric("Tổng kết", sv["Tong_ket"])
c5.metric("Xếp loại", sv["Xep_loai"])

# 6. Biểu đồ cột điểm tổng kết
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ và tên"], df["Tong_ket"], color="#5B9BD5")
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
st.pyplot(fig)

# 7. Thông tin người thực hiện (chữ nhỏ ở cuối trang)
st.divider()
st.caption("Người thực hiện: [Nhập Họ và tên của bạn] - MSSV: [Nhập MSSV của bạn]")