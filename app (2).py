import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="🎓")

# ---------- 1. Tạo DataFrame ----------
data = {
    "Ho_ten": ["Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Quốc Dũng", "Hoàng Thu Hà",
               "Vũ Ngọc Lan", "Đặng Quang Minh", "Bùi Hoài Nam", "Ngô Gia Phúc", "Đỗ Thùy Trang"],
    "Chuyen_can": [9, 9, 8, 10, 8, 7, 9, 7, 8, 10],
    "Giua_ky":    [8, 8, 6, 9, 7, 5, 8.5, 7, 7, 9],
    "Cuoi_ky":    [7.5, 8.2, 6.2, 9, 7.2, 5.6, 8.7, 6.8, 7.7, 9.2],
}
df = pd.DataFrame(data)

# ---------- 2. Điểm tổng kết ----------
df["Tong_ket"] = (0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]).round(2)

# ---------- 3. Xếp loại ----------
def xep_loai(d):
    if d >= 8.5:
        return "Giỏi"
    elif d >= 7.0:
        return "Khá"
    elif d >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# ---------- Giao diện ----------
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Bảng điểm
st.subheader("Bảng điểm")
bang = df.rename(columns={
    "Ho_ten": "Họ tên", "Chuyen_can": "Chuyên cần", "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ", "Tong_ket": "Tổng kết", "Xep_loai": "Xếp loại"})
st.dataframe(bang, use_container_width=True, hide_index=True)

# Thống kê
st.subheader("Thống kê")
tb = df["Tong_ket"].mean()
cao = df.loc[df["Tong_ket"].idxmax()]
thap = df.loc[df["Tong_ket"].idxmin()]
so_dat = int((df["Tong_ket"] >= 5).sum())

c1, c2 = st.columns(2)
c1.metric("Điểm trung bình của lớp", f"{tb:.2f}")
c2.metric("Số sinh viên đạt (≥ 5)", f"{so_dat}/{len(df)}")
st.success(f"Cao nhất: **{cao['Ho_ten']}** – {cao['Tong_ket']:.2f}")
st.error(f"Thấp nhất: **{thap['Ho_ten']}** – {thap['Tong_ket']:.2f}")

# Chọn sinh viên
st.subheader("Tra cứu sinh viên")
ten = st.selectbox("Chọn sinh viên:", df["Ho_ten"])
sv = df[df["Ho_ten"] == ten].iloc[0]
a, b, c = st.columns(3)
a.metric("Chuyên cần", sv["Chuyen_can"])
b.metric("Giữa kỳ", sv["Giua_ky"])
c.metric("Cuối kỳ", sv["Cuoi_ky"])
d, e = st.columns(2)
d.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")
e.metric("Xếp loại", sv["Xep_loai"])

# Biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="#4C9AFF")
ax.invert_yaxis()
ax.set_xlim(0, 10)
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_title("Điểm tổng kết của 10 sinh viên")
for i, v in enumerate(df["Tong_ket"]):
    ax.text(v + 0.1, i, f"{v:.2f}", va="center", fontsize=8)
st.pyplot(fig)

# Chân trang
st.markdown("---")
st.markdown("<p style='font-size:12px; color:gray;'>Người thực hiện: Trương Gia Bảo Ngọc – MSSV: 051308013326</p>",
            unsafe_allow_html=True)
