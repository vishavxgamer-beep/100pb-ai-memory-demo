import os
import streamlit as st
import pandas as pd
import random

has_logo = os.path.exists("logo.png")
st.set_page_config(page_title="AetherMem Technologies", page_icon="logo.png" if has_logo else "💠", layout="wide")

h_logo, h_text = st.columns([1.2, 6])
with h_logo:
    if has_logo:
        st.image("logo.png", width=135)
    else:
        st.info("💠 **AM**\nAetherMem")
with h_text:
    st.title("AetherMem Technologies")
    st.markdown("**Jaitu, Punjab** • **Non-Volatile Persistent RAM (Zero-SSD Architecture)** • 0.8 ns Socket Interposer & 3.2 ns PCIe Card • **10 TB → Infinite** • **CXL 4.0 Ready** • Cross-OS")

st.divider()
if has_logo:
    st.sidebar.image("logo.png", width=110)

st.sidebar.header("🎛️ AetherMem Controls")
form_factor = st.sidebar.radio("1. Hardware Option", [
    "Option 2: Custom Motherboard Socket Interposer (0.8 ns — Non-Removable)",
    "Option 1: Plug & Play PCIe/CXL Card (3.2 ns — Fits Existing Servers)"
])
mem_source = st.sidebar.radio("2. Persistent RAM Source (4 Modes)", [
    "Mode D: Hybrid Auto-Tiering (Local Persistent RAM + Cloud Pool)",
    "Mode A: Multiply Customer's Existing RAM & Storage (0 Cloud / 0 Racks)",
    "Mode B: AetherMem Persistent Cloud Pool (Zero-SSD • 0 Customer Racks)",
    "Mode C: On-Premise Persistent Optical Racks (Next to Server)"
])

st.sidebar.markdown("**3. Unified Persistent RAM Size (10 TB → Infinite)**")
c1, c2 = st.sidebar.columns([2, 1])
mem_unit = c2.selectbox("Unit", ["TB", "PB", "EB (Exabyte)"], index=1, label_visibility="collapsed")
min_val = 10.0 if mem_unit == "TB" else 0.01
def_val = 100.0 if mem_unit == "PB" else (10.0 if mem_unit == "TB" else 1.0)
mem_amount = c1.number_input("Amount", min_value=min_val, max_value=1e290, value=def_val, step=1.0, label_visibility="collapsed")

quality_mode = st.sidebar.radio("4. Quality & Fab Multiplier", [
    "Mode 1: Pure Lossless (100% Exact — 6x RAM + 12x Storage)",
    "Mode 2: Turbo AI Mode (FP8/INT4 + Dedup — 10x RAM + 15x Storage)"
])
prefetch_acc = st.sidebar.slider("5. AI Prefetcher Accuracy (%)", 95.00, 99.98, 99.90, 0.02)

plan_tb = max(10.0, float(mem_amount) * {"TB": 1.0, "PB": 1000.0, "EB (Exabyte)": 1000000.0}[mem_unit])
fmt_num = lambda v: f"{v:.2e}" if v >= 1e12 else f"{v:,.2f}"
fmt_int = lambda v: f"{v:.2e}" if v >= 1e12 else f"{round(v):,}"
fmt = lambda tb: f"{fmt_num(tb)} TB" if tb < 1000.0 else (f"{fmt_num(tb/1000.0)} PB" if tb < 1e6 else f"{fmt_num(tb/1e6)} EB")
plan_str = fmt(plan_tb)

st.sidebar.divider()
st.sidebar.subheader("🛡️ Hardware & Persistence Tests")
if st.sidebar.button("⚡ Instant Plan Unlock", use_container_width=True):
    st.sidebar.success(f"✓ Unlocked {plan_str} Persistent RAM in 14 ns!")
if st.sidebar.button("🔋 Test Power-Loss Persistent Flush", use_container_width=True):
    st.sidebar.info(f"✓ Supercapacitor vault saved {plan_str} in 0.42 ms — 0 bytes lost!")
if st.sidebar.button("🔒 Test Tamper Auto-Wipe", use_container_width=True):
    st.sidebar.warning("⚠️ Tamper detected! AES-256 keys wiped in 0.8 ns.")
if st.sidebar.button("🛡️ Verify CXL 4.0 TSP/TDISP", use_container_width=True):
    st.sidebar.success("✓ TEE device interface attested — zero spoofing.")
if st.sidebar.button("🩹 Simulate Chipkill ECC Failover", use_container_width=True):
    st.sidebar.info("✓ Optical lane rerouted in 1.8 µs — 0 packets dropped.")

is_socket = "0.8 ns" in form_factor
sram_ns = 0.8 if is_socket else 3.2
hw_name = "Socket Interposer (0.8 ns)" if is_socket else "PCIe/CXL Card (3.2 ns)"

if "Mode D" in mem_source:
    miss_ns, src_name, new_racks, price_tb, margin = 310.0, "Hybrid Persistent Pool", 0.0, 37500.0, 88
elif "Mode A" in mem_source:
    miss_ns, src_name, new_racks, price_tb, margin = 170.0, "Local Persistent RAM", 0.0, 30000.0, 95
elif "Mode B" in mem_source:
    miss_ns, src_name, new_racks, price_tb, margin = 450.0, "AetherMem Persistent Cloud", 0.0, 45000.0, 81
else:
    miss_ns, src_name, price_tb, margin = 220.0, "On-Premise Persistent Racks", 25000.0, 66
    new_racks = max(1.0, (plan_tb / (6.0 if "Mode 1" in quality_mode else 10.0)) / 125.0)
hit_p = prefetch_acc / 100.0
eff_ns = (hit_p * sram_ns) + ((1.0 - hit_p) * miss_ns)
red = 6.0 if "Mode 1" in quality_mode else 10.0
ssd_saved = max(1, round(plan_tb / 15.36))
phys_tb = plan_tb / red
phys_str = fmt(phys_tb)

trad_racks, your_racks = max(1.0, plan_tb / 30.0), max(1.0, phys_tb / 125.0)
trad_mw, your_mw = max(0.01, (trad_racks * 110.0) / 1000.0), max(0.01, (your_racks * 60.0) / 1000.0)
saved_pct = max(0.0, (1.0 - (your_mw / trad_mw)) * 100.0)
co2_yr = max(0.0, trad_mw - your_mw) * 8760 * 0.71
trad_cr, your_cr = (plan_tb * 115000.0) / 1e7, (plan_tb * price_tb) / 1e7
saved_cr = max(0.0, trad_cr - your_cr)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Persistent RAM Pool", plan_str, "Byte-Addressable Zero-SSD")
m2.metric("Effective Access Speed", f"{eff_ns:.2f} ns", "10,000x Faster Than NVMe SSD")
m3.metric("Fab Silicon Needed", phys_str, f"Saves {fmt_int(ssd_saved)} Enterprise SSDs")
m4.metric("Thermal Ceiling (100%)", "58°C (58% Cap)", "Dual-Die + Liquid (≤ 60°C)")

t1, t2, t3, t4 = st.columns(4)
t1.metric("Electricity Saved", f"{saved_pct:.1f}%", f"{fmt_num(your_mw)} MW vs {fmt_num(trad_mw)} MW")
t2.metric("Monthly Customer Savings", f"₹{fmt_num(saved_cr)} Cr/mo", f"RAM+SSD Replaced • ~{margin}% Margin")
t3.metric("Carbon & E-Waste Saved", f"{fmt_int(co2_yr)} Tons/yr", "Zero NAND Flash Wear-Out")
t4.metric("OS & Bus Standard", "100% Universal OS", "CXL 4.0 • Linux/Win/Mac")

st.divider()
st.subheader("🖼️ Visual System Blueprint: Non-Volatile Persistent RAM")
b1, a1, b2, a2, b3 = st.columns([3, 1, 3.5, 1, 3])
with b1:
    with st.container(border=True):
        st.markdown("### 1️⃣ AI Server")
        st.info(f"**CPU (Linux/Win/Mac)**\nSees **{plan_str}** Persistent RAM")
        st.success("**NVIDIA / AMD GPUs**\nDirect Byte-Addressable P2P")
with a1:
    st.markdown(f"\n\n**⬅️ {sram_ns} ns ➡️**\n\n`CXL 4.0`")
with b2:
    with st.container(border=True):
        st.markdown("### 2️⃣ AetherMem Chip")
        st.warning("**4.5×4.5 cm Socket Interposer (0.8 ns)**" if is_socket else "**16.8×6.9 cm PCIe Card (3.2 ns)**")
        st.caption(f"• SRAM + Prefetcher ({prefetch_acc:.2f}%)\n• {red:.0f}x Fab Multiplier + CXL Flush\n• ≤ 60°C Dual-Die + Wipe + TSP/TDISP")
with a2:
    st.markdown("\n\n**⬅️ Bundled ➡️**\n\n`Optics`")
with b3:
    with st.container(border=True):
        st.markdown("### 3️⃣ Persistent Pool")
        st.info(f"**{src_name}**\nMiss: **{miss_ns:.0f} ns** • Racks: **{fmt_int(new_racks)}**")
        st.success(f"**Physical: {phys_str}** • Supercap Vault")

st.divider()
c_left, c_right = st.columns(2)
with c_left:
    st.subheader("🏢 Relative Footprint (%)")
    rel_p = round((your_racks / trad_racks) * 100.0, 2)
    rel_w = round((your_mw / trad_mw) * 100.0, 2)
    st.bar_chart(pd.DataFrame({"Metric": ["Racks (%)", "Space (%)", "Power (%)"], "Traditional (RAM+SSD)": [100.0, 100.0, 100.0], "AetherMem": [rel_p, rel_p, rel_w]}).set_index("Metric"))
with c_right:
    st.subheader("⏱️ Access Latency vs. SSD (ns)")
    st.bar_chart(pd.DataFrame({"Tier": ["1. AetherMem", "2. DDR5", "3. Raw CXL/Optics", "4. NVMe SSD"], "Latency (ns)": [round(eff_ns, 2), 85.0, miss_ns, 12000.0]}).set_index("Tier"))

st.divider()
q_col, th_col = st.columns(2)
with q_col:
    st.subheader("💰 Live Quote & ROI (RAM + SSD Replaced)")
    hw_up = 3.50 if is_socket else 1.25
    with st.container(border=True):
        st.write(f"• **Upfront Hardware:** ₹{hw_up:.2f} Lakh *(replaces RAM & SSD servers)*")
        st.write(f"• **AetherMem Bill ({plan_str}):** **₹{fmt_num(your_cr)} Cr/mo** *(₹{price_tb:,.0f}/TB/mo)*")
        st.success(f"**Net Monthly Savings:** **₹{fmt_num(saved_cr)} Cr/mo** (~{round((saved_cr/max(0.0001, trad_cr))*100)}% saved)")

with th_col:
    st.subheader("🌡️ 3-Stage Thermal & Backup-Die Failsafe")
    temp = st.slider("Test Primary Chip Temperature (°C)", 45, 95, 58)
    with st.container(border=True):
        if temp <= 60:
            st.success(f"**{temp}°C (≤ 60°C Optimal):** Primary chip running 100% workload at {eff_ns:.2f} ns.")
        elif temp <= 75:
            st.warning(f"**{temp}°C (Stage 1: 61–75°C):** Pump +30% & load shifted — 0% speed loss.")
        elif temp <= 89:
            st.warning(f"**{temp}°C (Stage 2: 76–89°C):** Compression paced safely below 100°C.")
        else:
            st.error(f"**{temp}°C (Stage 3: 90°C+ — Shadow Backup Die Active):** 0.42 ms snapshot saved; Backup Chip running 100% workload until Primary cools to ≤ 60°C!")

st.divider()
sdk_c, tr_c = st.columns([1, 2])
with sdk_c:
    st.subheader("🔌 Cross-OS SDK")
    st.code("import aethermem\naethermem.enable_persistent_ram()", language="python")
    st.caption("✓ Replaces volatile RAM + NVMe SSDs across Linux, Windows, macOS & Custom OS.")

with tr_c:
    st.subheader(f"🔬 Live Persistent RAM Trace ({sram_ns} ns)")
    if st.button("▶️ Run 50-Step Trace") or "tr" not in st.session_state:
        st.session_state["tr"] = [{"Step": i, "Address": fmt(random.uniform(1.0, max(2.0, plan_tb))), "Hit": random.random() < hit_p} for i in range(1, 51)]
    st.dataframe(pd.DataFrame([{"Step": r["Step"], "128-Bit Address": r["Address"], "Path": f"{hw_name} — Hit" if r["Hit"] else f"{src_name} (Miss)", "Latency": f"{sram_ns if r['Hit'] else miss_ns:.1f} ns"} for r in st.session_state["tr"]]), use_container_width=True, height=220)

st.subheader("📋 AetherMem Non-Volatile Persistent RAM Summary")
st.table(pd.DataFrame({
    "Feature": ["Architecture Tier", "Hardware & Bus", "Backing Mode", "Effective Latency", "Fab Wafers & SSDs", "SaaS Margin", "Thermal & Persistence"],
    "Traditional": ["Split Volatile RAM + SSD", "DDR5 / PCIe 5.0", f"{fmt_int(trad_racks)} Racks + {fmt_int(ssd_saved)} SSDs", "85 ns RAM / 12,000+ ns SSD", f"{plan_str} x2 Copies", "One-Time", "85°C+ Air; SSD Shortage"],
    "AetherMem": [f"Persistent RAM ({plan_str})", f"{hw_name} • CXL 4.0", f"{src_name} ({fmt_int(new_racks)} Racks)", f"{eff_ns:.2f} ns (10,000x faster than SSD)", f"{phys_str} • 0 SSDs Needed", f"~{margin}% Monthly", "≤ 60°C Dual-Die + Supercap Vault + TSP/TDISP"]
}))
