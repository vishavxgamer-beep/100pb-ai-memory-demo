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
    st.markdown("**Jaitu, Punjab** • 0.8 ns Socket Interposer & 3.2 ns PCIe Card • **10 TB → Infinite** Scaling • **CXL 4.0 Ready** • Cross-OS (Linux, Win, macOS, Custom)")

st.divider()
if has_logo:
    st.sidebar.image("logo.png", width=110)

st.sidebar.header("🎛️ AetherMem Controls")
form_factor = st.sidebar.radio("1. Hardware Option", [
    "Option 2: Custom Motherboard Socket Interposer (0.8 ns — Non-Removable)",
    "Option 1: Plug & Play PCIe/CXL Card (3.2 ns — Fits Existing Servers)"
])
mem_source = st.sidebar.radio("2. Memory Pool Source (4 Modes)", [
    "Mode D: Hybrid Auto-Tiering (Local RAM + Cloud Overflow)",
    "Mode A: Multiply Customer's Existing RAM (0 Cloud / 0 Racks)",
    "Mode B: AetherMem Cloud Optical Pool (0 Customer Racks)",
    "Mode C: On-Premise Optical Racks (Next to Server)"
])

st.sidebar.markdown("**3. Enterprise Memory (Min 10 TB → Infinite)**")
c1, c2 = st.sidebar.columns([2, 1])
mem_unit = c2.selectbox("Unit", ["TB", "PB", "EB (Exabyte)"], index=1, label_visibility="collapsed")
min_val = 10.0 if mem_unit == "TB" else 0.01
def_val = 100.0 if mem_unit == "PB" else (10.0 if mem_unit == "TB" else 1.0)
mem_amount = c1.number_input("Amount", min_value=min_val, max_value=1e290, value=def_val, step=1.0, label_visibility="collapsed")

quality_mode = st.sidebar.radio("4. Quality & Compression", [
    "Mode 1: Pure Lossless (100% Exact — 6x Reduction)",
    "Mode 2: Turbo AI Mode (FP8/INT4 + Lossless — 10x Reduction)"
])
prefetch_acc = st.sidebar.slider("5. AI Prefetcher Accuracy (%)", 95.00, 99.98, 99.90, 0.02)

plan_tb = max(10.0, float(mem_amount) * {"TB": 1.0, "PB": 1000.0, "EB (Exabyte)": 1000000.0}[mem_unit])
fmt_num = lambda v: f"{v:.2e}" if v >= 1e12 else f"{v:,.2f}"
fmt_int = lambda v: f"{v:.2e}" if v >= 1e12 else f"{round(v):,}"
fmt = lambda tb: f"{fmt_num(tb)} TB" if tb < 1000.0 else (f"{fmt_num(tb/1000.0)} PB" if tb < 1e6 else f"{fmt_num(tb/1e6)} EB")
plan_str = fmt(plan_tb)

st.sidebar.divider()
st.sidebar.subheader("🛡️ Hardware & Telemetry Tests")
if st.sidebar.button("⚡ Instant Plan Unlock", use_container_width=True):
    st.sidebar.success(f"✓ Unlocked {plan_str} in 14 ns — Zero Reboot!")
if st.sidebar.button("📸 Sub-ms AI Snapshot", use_container_width=True):
    st.sidebar.info(f"✓ {plan_str} Checkpoint saved in 0.42 ms!")
if st.sidebar.button("🔒 Test Tamper Auto-Wipe", use_container_width=True):
    st.sidebar.warning("⚠️ Tamper detected! AES-256 keys wiped in 0.8 ns.")
if st.sidebar.button("🛡️ Verify TSP/TDISP Attestation", use_container_width=True):
    st.sidebar.success("✓ CXL 4.0 TEE attested — zero spoofing.")
if st.sidebar.button("🩹 Simulate Chipkill ECC Failover", use_container_width=True):
    st.sidebar.info("✓ Optical lane fault rerouted in 1.8 µs — 0 packets dropped.")

is_socket = "0.8 ns" in form_factor
sram_ns = 0.8 if is_socket else 3.2
hw_name = "Socket Interposer (0.8 ns)" if is_socket else "PCIe/CXL Card (3.2 ns)"

if "Mode D" in mem_source:
    miss_ns, src_name, new_racks, price_tb, margin = 310.0, "Hybrid (Local + Cloud)", 0.0, 37500.0, 88
elif "Mode A" in mem_source:
    miss_ns, src_name, new_racks, price_tb, margin = 170.0, "Local DDR5 RAM", 0.0, 30000.0, 95
elif "Mode B" in mem_source:
    miss_ns, src_name, new_racks, price_tb, margin = 450.0, "AetherMem Cloud Pool", 0.0, 45000.0, 81
else:
    miss_ns, src_name, price_tb, margin = 220.0, "On-Premise Racks", 25000.0, 66
    new_racks = max(1.0, (plan_tb / (6.0 if "Mode 1" in quality_mode else 10.0)) / 125.0)

hit_p = prefetch_acc / 100.0
eff_ns = (hit_p * sram_ns) + ((1.0 - hit_p) * miss_ns)
red = 6.0 if "Mode 1" in quality_mode else 10.0
phys_tb = plan_tb / red
phys_str = fmt(phys_tb)

trad_racks, your_racks = max(1.0, plan_tb / 30.0), max(1.0, phys_tb / 125.0)
trad_mw, your_mw = max(0.01, (trad_racks * 110.0) / 1000.0), max(0.01, (your_racks * 60.0) / 1000.0)
saved_pct = max(0.0, (1.0 - (your_mw / trad_mw)) * 100.0)
co2_yr = max(0.0, trad_mw - your_mw) * 8760 * 0.71
trad_cr, your_cr = (plan_tb * 90000.0) / 1e7, (plan_tb * price_tb) / 1e7
saved_cr = max(0.0, trad_cr - your_cr)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Active Unified Memory", plan_str, "Min 10 TB → Infinite (128-Bit)")
m2.metric("Effective Read Speed", f"{eff_ns:.2f} ns", f"{sram_ns} ns Hit / {miss_ns:.0f} ns CXL 4.0 Miss")
m3.metric("Physical Silicon Needed", phys_str, f"{red:.0f}x Silicon Multiplier")
m4.metric("Thermal Load (100% Load)", "58°C (58% Cap)", "Dual-Die + Liquid (≤ 60°C)")

t1, t2, t3, t4 = st.columns(4)
t1.metric("Electricity Saved", f"{saved_pct:.1f}%", f"{fmt_num(your_mw)} MW vs {fmt_num(trad_mw)} MW")
t2.metric("Customer Monthly Savings", f"₹{fmt_num(saved_cr)} Cr/mo", f"AetherMem Margin: ~{margin}%")
t3.metric("Carbon (CO₂) Avoided", f"{fmt_int(co2_yr)} Tons/yr", "Resource Sustainability")
t4.metric("OS & Bus Compatibility", "100% Universal OS", "CXL 4.0 • Linux/Win/Mac")

st.divider()
st.subheader("🖼️ Visual System Blueprint")
b1, a1, b2, a2, b3 = st.columns([3, 1, 3.5, 1, 3])
with b1:
    with st.container(border=True):
        st.markdown("### 1️⃣ AI Server")
        st.info(f"**CPU (Linux/Win/Mac)**\nSees **{plan_str}** Native RAM")
        st.success("**NVIDIA / AMD GPUs**\nDirect P2P (Zero CPU Copy)")
with a1:
    st.markdown(f"\n\n**⬅️ {sram_ns} ns ➡️**\n\n`CXL 4.0`")
with b2:
    with st.container(border=True):
        st.markdown("### 2️⃣ AetherMem Chip")
        st.warning("**4.5×4.5 cm Socket Interposer (0.8 ns)**" if is_socket else "**16.8×6.9 cm PCIe Card (3.2 ns)**")
        st.caption(f"• On-Die SRAM + Prefetcher ({prefetch_acc:.2f}%)\n• {red:.0f}x Squeezer + Shadow Backup Die\n• ≤ 60°C Liquid + Auto-Wipe + TSP/TDISP")
with a2:
    st.markdown("\n\n**⬅️ Bundled ➡️**\n\n`Optics`")
with b3:
    with st.container(border=True):
        st.markdown("### 3️⃣ Memory Pool")
        st.info(f"**{src_name}**\nMiss: **{miss_ns:.0f} ns** • Racks: **{fmt_int(new_racks)}**")
        st.success(f"**Physical: {phys_str}** → **{plan_str}**")

st.divider()
c_left, c_right = st.columns(2)
with c_left:
    st.subheader("🏢 Relative Footprint (%)")
    rel_p = round((your_racks / trad_racks) * 100.0, 2)
    rel_w = round((your_mw / trad_mw) * 100.0, 2)
    st.bar_chart(pd.DataFrame({"Metric": ["Racks (%)", "Space (%)", "Power (%)"], "Traditional": [100.0, 100.0, 100.0], "AetherMem": [rel_p, rel_p, rel_w]}).set_index("Metric"))
with c_right:
    st.subheader("⏱️ Read Latency (ns)")
    st.bar_chart(pd.DataFrame({"Tier": ["1. AetherMem", "2. DDR5", "3. Raw CXL/Optics", "4. SSD"], "Latency (ns)": [round(eff_ns, 2), 85.0, miss_ns, 12000.0]}).set_index("Tier"))

st.divider()
q_col, th_col = st.columns(2)
with q_col:
    st.subheader("💰 Live Quote & ROI Calculator")
    hw_up = 3.50 if is_socket else 1.25
    with st.container(border=True):
        st.write(f"• **Upfront Hardware:** ₹{hw_up:.2f} Lakh *(vs. ₹35–50+ Lakh traditional)*")
        st.write(f"• **AetherMem Bill ({plan_str}):** **₹{fmt_num(your_cr)} Cr/mo** *(₹{price_tb:,.0f}/TB/mo)*")
        st.success(f"**Net Monthly Savings:** **₹{fmt_num(saved_cr)} Cr/mo** (~{round((saved_cr/max(0.0001, trad_cr))*100)}% saved)")

with th_col:
    st.subheader("🌡️ 3-Stage Thermal & Backup-Die Failsafe")
    temp = st.slider("Test Primary Chip Temperature (°C)", 45, 95, 58)
    with st.container(border=True):
        if temp <= 60:
            st.success(f"**{temp}°C (≤ 60°C Optimal):** Primary chip running 100% workload at {eff_ns:.2f} ns.")
        elif temp <= 75:
            st.warning(f"**{temp}°C (Stage 1: 61–75°C):** Liquid pump +30% & writes shifted to cooler banks — 0% speed loss.")
        elif temp <= 89:
            st.warning(f"**{temp}°C (Stage 2: 76–89°C):** Compression paced safely below 100°C silicon limit.")
        else:
            st.error(f"**{temp}°C (Stage 3: 90°C+ — Shadow Backup Die Active):** 0.42 ms snapshot saved; Backup Chip running 100% workload seamlessly until Primary Chip cools back to ≤ 60°C!")

st.divider()
sdk_c, tr_c = st.columns([1, 2])
with sdk_c:
    st.subheader("🔌 Cross-OS SDK")
    st.code("import aethermem\naethermem.enable_elastic_ram()", language="python")
    st.caption("✓ Linux, Windows, macOS & Custom OS via CXL 4.0 / ACPI.")

with tr_c:
    st.subheader(f"🔬 Live AI Trace ({sram_ns} ns Mode)")
    if st.button("▶️ Run 50-Step Trace") or "tr" not in st.session_state:
        st.session_state["tr"] = [{"Step": i, "Address": fmt(random.uniform(1.0, max(2.0, plan_tb))), "Hit": random.random() < hit_p} for i in range(1, 51)]
    st.dataframe(pd.DataFrame([{"Step": r["Step"], "Address": r["Address"], "Path": f"{hw_name} — Hit" if r["Hit"] else f"{src_name} (Miss)", "Latency": f"{sram_ns if r['Hit'] else miss_ns:.1f} ns"} for r in st.session_state["tr"]]), use_container_width=True, height=220)

st.subheader("📋 AetherMem Full-Stack Summary")
st.table(pd.DataFrame({
    "Feature": ["Scaling", "Hardware & Bus", "Backing Mode", "OS Support", "Latency", "Silicon", "SaaS Margin", "Thermal & Security"],
    "Traditional": ["Fixed (~1–4 TB)", "DDR5 / PCIe 5.0", f"{fmt_int(trad_racks)} Racks", "OS-Specific", "85–400+ ns", plan_str, "One-Time", "85°C+ Air; Removable"],
    "AetherMem": [f"10 TB → Infinite ({plan_str})", f"{hw_name} • CXL 4.0", f"{src_name} ({fmt_int(new_racks)} Racks)", "Linux, Win, Mac, Custom", f"{eff_ns:.2f} ns", f"{phys_str} ({red:.0f}x)", f"~{margin}% Monthly", "≤ 60°C Dual-Die Failover + Wipe + TSP/TDISP"]
}))
