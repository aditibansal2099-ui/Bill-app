import streamlit as st
from io import StringIO
import datetime

# ---------- PAGE SETTINGS ----------
st.set_page_config(
    page_title="Smart Bill Calculator",
    page_icon="🧾",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------- STYLING (Black & White Theme) ----------
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #000000, #333333);
    color: white;
}
[data-testid="stHeader"] {background: rgba(0,0,0,0);}
[data-testid="stSidebar"] {background-color: #00000050;}
div.stButton > button {
    background-color: #FFFFFF;
    color: #000000;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
}
div.stButton > button:hover {
    background-color: #BFBFBF;
    color: #000;
}
input, textarea {
    color: black !important;
}
h1, h2, h3, h4 {
    color: #FFFFFF;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# ---------- LOGO AND HEADER ----------
st.image("logo.png", width=120)  # <-- place your logo image in the same folder
st.markdown("<h1 style='text-align:center;'>Smart Bill Calculator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Created by Aditi Bansal</p>", unsafe_allow_html=True)
st.divider()

# ---------- PASSWORD CHECK ----------
def check_password():
    PASSWORD = st.secrets.get("APP_PASSWORD", None)
    if PASSWORD is None:
        PASSWORD = "bill maker"

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if st.session_state.logged_in:
        return True

    with st.form("login_form"):
        st.write("🔐 *Enter password to open the Bill App*")
        pwd = st.text_input("Password", type="password", placeholder="Enter password here")
        submitted = st.form_submit_button("Open App 💡")
        if submitted:
            if pwd == PASSWORD:
                st.session_state.logged_in = True
                st.experimental_rerun()
            else:
                st.error("❌ Wrong password! Try again.")

    return False

if not check_password():
    st.stop()

# ---------- INPUT FORM ----------
st.subheader("Enter Bill Details 👇")
with st.form("bill_form"):
    ItemName = st.text_input("Item Name", placeholder="Enter product name")
    Quantity = st.number_input("Quantity", min_value=0.0, step=1.0, format="%.0f")
    Price = st.number_input("Price per item (₹)", min_value=0.0, step=0.01, format="%.2f")
    Gst = st.number_input("GST (%)", min_value=0.0, step=0.01, format="%.2f")
    Discount = st.number_input("Discount (%)", min_value=0.0, step=0.01, format="%.2f")
    submitted = st.form_submit_button("Calculate 💰")

# ---------- CALCULATIONS ----------
if submitted:
    Rate = Quantity * Price
    GstAmount = Gst / 100 * Rate
    Total = Rate + GstAmount
    Dis = Total * Discount / 100
    FinalAmount = Total - Dis

    st.success("✅ Final amount calculated successfully!")
    st.markdown("### 🧾 Bill Summary")
    st.write(f"*Item Name:* {ItemName}")
    st.write(f"*Quantity:* {Quantity}")
    st.write(f"*Price (per item):* ₹ {Price:.2f}")
    st.write(f"*Rate (Quantity × Price):* ₹ {Rate:.2f}")
    st.write(f"*GST ({Gst:.2f}%):* ₹ {GstAmount:.2f}")
    st.write(f"*Total (Rate + GST):* ₹ {Total:.2f}")
    st.write(f"*Discount ({Discount:.2f}%):* -₹ {Dis:.2f}")
    st.markdown(f"### 💵 *Final Amount: ₹ {FinalAmount:.2f}*")

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    invoice = StringIO()
    invoice.write("Smart Bill Calculator\n")
    invoice.write(f"Date: {now}\n\n")
    invoice.write(f"Item Name: {ItemName}\n")
    invoice.write(f"Quantity: {Quantity}\n")
    invoice.write(f"Price per item: ₹ {Price:.2f}\n")
    invoice.write(f"Rate: ₹ {Rate:.2f}\n")
    invoice.write(f"GST ({Gst:.2f}%): ₹ {GstAmount:.2f}\n")
    invoice.write(f"Total: ₹ {Total:.2f}\n")
    invoice.write(f"Discount ({Discount:.2f}%): -₹ {Dis:.2f}\n")
    invoice.write(f"Final Amount: ₹ {FinalAmount:.2f}\n")
    invoice.seek(0)

    st.download_button("📥 Download Bill (txt)", invoice.getvalue(), file_name="bill.txt", mime="text/plain")
