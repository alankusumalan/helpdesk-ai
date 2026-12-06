"""HelpDesk AI 0.1 — demo triase tiket customer service."""

import hmac
import json
from datetime import datetime, timezone
from uuid import uuid4

import streamlit as st

from ticket_ai import analisis_tiket

st.set_page_config(page_title="HelpDesk AI", page_icon="🎧", layout="wide")

try:
    API_KEY = st.secrets["GROQ_API_KEY"]
    APP_PASSWORD = st.secrets["APP_PASSWORD"]
except (KeyError, FileNotFoundError):
    st.error("Secrets GROQ_API_KEY dan APP_PASSWORD belum diatur di Streamlit.")
    st.stop()

if not API_KEY or not APP_PASSWORD:
    st.error("GROQ_API_KEY atau APP_PASSWORD belum diisi.")
    st.stop()

st.sidebar.title("🎧 HelpDesk AI")
st.sidebar.caption("Customer Support Copilot • v0.1")
password = st.sidebar.text_input("Password demo", type="password")
if not hmac.compare_digest(password, APP_PASSWORD):
    st.title("🎧 HelpDesk AI")
    st.info("Masukkan password demo di sidebar untuk mengakses aplikasi.")
    st.stop()

if "tickets" not in st.session_state:
    st.session_state.tickets = []
if "latest_ticket" not in st.session_state:
    st.session_state.latest_ticket = None

halaman = st.sidebar.radio("Navigasi", ["🧠 Analisis Tiket", "📋 Ticket Dashboard", "ℹ️ About Project"])
st.sidebar.divider()
st.sidebar.caption("Demo edukasi • Data simulasi saja")

if halaman == "🧠 Analisis Tiket":
    st.title("🧠 AI Ticket Analyzer")
    st.write("Tempel keluhan pelanggan. AI akan mengusulkan kategori, prioritas, dan draf balasan.")
    st.warning("Gunakan data simulasi. Jangan masukkan nama lengkap, alamat, OTP, data rekening, atau data pelanggan asli.")

    with st.form("analisis_form"):
        kanal = st.selectbox("Kanal masuk", ["Chat", "Email", "Marketplace", "Media Sosial"])
        pesan = st.text_area(
            "Pesan pelanggan",
            placeholder="Contoh: Paket saya belum datang padahal sudah melewati estimasi. Saya perlu barangnya untuk acara besok. Bisa dibantu?",
            height=160,
            max_chars=3000,
        )
        submit = st.form_submit_button("✨ Analisis Tiket", type="primary")

    if submit:
        if len(pesan.strip()) < 15:
            st.warning("Masukkan keluhan minimal 15 karakter.")
        else:
            with st.spinner("Menganalisis tiket melalui Groq..."):
                try:
                    hasil = analisis_tiket(pesan, kanal, API_KEY)
                except Exception as exc:
                    st.error("Analisis gagal. Periksa konfigurasi API, kuota, dan koneksi.")
                    st.caption(f"Jenis error: {type(exc).__name__}")
                else:
                    ticket = {
                        "id": f"HD-{uuid4().hex[:8].upper()}",
                        "waktu_utc": datetime.now(timezone.utc).isoformat(),
                        "kanal": kanal,
                        "pesan": pesan.strip(),
                        "status": "Perlu Ditinjau",
                        **hasil,
                    }
                    st.session_state.tickets.append(ticket)
                    st.session_state.latest_ticket = ticket
                    st.success("Analisis selesai. Petugas tetap harus memeriksa hasil AI.")

    ticket = st.session_state.latest_ticket
    if ticket:
        st.divider()
        st.subheader(f"Hasil Analisis — {ticket['id']}")
        c1, c2, c3 = st.columns(3)
        c1.metric("Kategori", ticket["kategori"])
        c2.metric("Prioritas", ticket["prioritas"])
        c3.metric("Eskalasi ke petugas", "Ya" if ticket["perlu_eskalasi"] else "Tidak")
        st.markdown("**Ringkasan:**")
        st.write(ticket["ringkasan"])
        st.markdown("**Alasan prioritas:**")
        st.write(ticket["alasan_prioritas"])
        st.markdown("**Tindakan yang disarankan:**")
        st.write(ticket["tindakan_berikutnya"])
        st.markdown("**Draf balasan untuk ditinjau petugas:**")
        st.text_area("Draf balasan", value=ticket["balasan_draft"], height=180)
        st.caption("Draf tidak dikirim ke pelanggan secara otomatis.")

elif halaman == "📋 Ticket Dashboard":
    st.title("📋 Ticket Dashboard")
    tickets = st.session_state.tickets
    a, b, c = st.columns(3)
    a.metric("Total tiket sesi ini", len(tickets))
    b.metric("Prioritas Tinggi/Kritis", sum(x["prioritas"] in ("Tinggi", "Kritis") for x in tickets))
    c.metric("Perlu eskalasi", sum(x["perlu_eskalasi"] for x in tickets))

    if not tickets:
        st.info("Belum ada tiket. Coba Analisis Tiket terlebih dahulu.")
    else:
        for ticket in reversed(tickets):
            with st.expander(f"{ticket['id']} • {ticket['kategori']} • {ticket['prioritas']}"):
                st.write("**Kanal:**", ticket["kanal"])
                st.write("**Keluhan:**", ticket["pesan"])
                st.write("**Ringkasan:**", ticket["ringkasan"])
                st.write("**Draf balasan:**", ticket["balasan_draft"])
                st.write("**Status:**", ticket["status"])

        st.download_button(
            "⬇️ Download semua tiket (JSON)",
            data=json.dumps(tickets, ensure_ascii=False, indent=2),
            file_name="helpdesk_ai_tickets.json",
            mime="application/json",
        )
        if st.button("🗑️ Hapus riwayat sesi"):
            st.session_state.tickets = []
            st.session_state.latest_ticket = None
            st.rerun()
    st.caption("Data hanya tersimpan selama sesi browser; tidak ada database pada versi 0.1.")

else:
    st.title("ℹ️ About HelpDesk AI")
    st.subheader("AI-Powered Customer Support Copilot")
    st.write(
        "Proyek portofolio AI Engineering yang membantu petugas customer service "
        "mengelompokkan keluhan, menyarankan prioritas, dan membuat draf balasan."
    )
    st.write("**Tech stack:** Python • Streamlit • Groq API • GPT-OSS 20B • JSON Structured Outputs")
    st.info("Versi ini tidak mengirim balasan, mengubah pesanan, memproses refund, atau menyimpan tiket secara permanen.")

st.divider()
st.caption("🎧 HelpDesk AI • Human-reviewed customer support • v0.1")
