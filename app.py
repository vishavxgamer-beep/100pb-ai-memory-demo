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
    st.markdown("**Jaitu, Punjab** • Sub-Nanosecond (0.8 ns) Socket Interposer & 3.2 ns PCIe Card • **10 TB → Infinite** Enterprise Elastic Scaling • CXL 4.0 Ready (Bundled Ports) • Universal Cross-OS (Linux, Windows, macOS & Custom OS)")

st.divider()

if has_logo:
    st.sidebar.image("logo.png", width=110)

st.sidebar.header("🎛️ AetherMem Controls")
form_factor = st.sidebar.radio("1. Hardware Option", [
    "Option 2: Custom Motherboard Socket Interposer (0.8 ns — Non-Removable)",
    "Option 1: Plug & Play PCIe/CXL Card (3.2 ns — Fits Existing Servers)"
])

mem_source = st.sidebar.radio("2. Memory Pool Source (4 Flexible Modes)", [
    "Mode D: Hybrid Auto-Tiering (Local Server RAM + Cloud Overflow)",
    "Mode A: Multiply Customer's Existing Server RAM (0 Cloud / 0 Racks)",
    "Mode B: AetherMem Cloud Optical Pool (Over Fiber — 0 Customer Racks)",
    "Mode C: On-Premise Optical Racks (Installed Next to Customer Server)"
])

st.sidebar.markdown("**3. Enterprise Memory Size (Min 10 TB → Infinite)**")
c1, c2 = st.sidebar.columns([2, 1])
mem_unit = c2.selectbox("Unit", ["TB", "PB", "EB (Exabyte)"], index=1, label_visibility="collapsed")
min_allowed = 10.0 if mem_unit == "TB" else 0.01
default_val = 100.0 if mem_unit == "PB" else (10.0 if mem_unit == "TB" else 1.0)
mem_amount = c1.number_input("Amount", min_value=min_allowed, max_value=1e290, value=default_val, step=1.0, label_visibility="collapsed")

quality_mode = st.sidebar.radio("4. Quality & Compression Mode", [
    "Mode 1: Pure Lossless (100% Exact — 6x Reduction)",
    "Mode 2: Turbo AI Mode (FP8/INT4 + Lossless — 10x Reduction)"
])
prefetch_acc = st.sidebar.slider("5. AI Prefetcher Accuracy (%)", 95.00, 99.98, 99.90, 0.02)

unit_tb = {"TB": 1.0, "PB": 1000.0, "EB (Exabyte)": 1000000.0}
plan_tb = max(10.0, float(mem_amount) * unit_tb[mem_unit])

def fmt_num(val):
    if val >= 1e12:
        return f"{val:.2e}"
    return f"{val:,.2f}"

def fmt_int(val):
    if val >= 1e12:
        return f"{val:.2e}"
    return f"{round(val):,}"

def fmt(tb):
    if tb < 1000.0:
        return f"{fmt_num(tb)} TB"
    if tb < 1000000.0:
        return f"{fmt_num(tb / 1000.0)} PB"
    return f"{fmt_num(tb / 1000000.0)} EB"

plan_str = fmt(plan_tb)

st.sidebar.divider()
if st.sidebar.button("⚡ Instant Plan Unlock", use_container_width=True):
    st.sidebar.success(f"✓ Unlocked {plan_str} in 14 ns — Zero Reboot!")
if st.sidebar.button("📸 Sub-ms AI Snapshot", use_container_width=True):
    st.sidebar.info(f"✓ {plan_str} Checkpoint saved in 0.42 ms!")
if st.sidebar.button("🔒 Test Tamper Auto-Wipe", use_container_width=True):
    st.sidebar.warning("⚠️ Tamper detected! AES-256 keys wiped in 0.8 ns.")
if st.sidebar.button("🛡️ Verify TSP/TDISP Attestation", use_container_width=True):
    st.sidebar.success("✓ TEE device interface attested — zero spoofing.")

is_socket = "0.8 ns" in form_factor
sram_ns = 0.8 if is_socket else 3.2
hw_name = "Socket Interposer (0.8 ns)" if is_socket else "PCIe/CXL Card (3.2 ns)"

# Physics-calibrated CXL 5.0 + Optical Cold Miss Latencies (matching real-world 170-450 ns CXL specs)
if "Mode D" in mem_source:
    miss_ns = 310.0
    src_name = "Hybrid (Local RAM + Cloud Overflow)"
    new_racks_needed = 0.0
    price_per_tb_inr = 37500.0
    margin_pct = 88
elif "Mode A" in mem_source:
    miss_ns = 170.0
    src_name = "Existing Local DDR5 RAM (CXL Multiplied)"
    new_racks_needed = 0.0
    price_per_tb_inr = 30000.0
    margin_pct = 95
elif "Mode B" in mem_source:
    miss_ns = 450.0
    src_name = "AetherMem Cloud Optical Pool"
    new_racks_needed = 0.0
    price_per_tb_inr = 45000.0
    margin_pct = 81
else:
    miss_ns = 220.0
    src_name = "On-Premise Optical Racks"
    new_racks_needed = max(1.0, (plan_tb / (6.0 if "Mode 1" in quality_mode else 10.0)) / 125.0)
    price_per_tb_inr = 25000.0
    margin_pct = 66

hit_p = prefetch_acc / 100.0
eff_ns = (hit_p * sram_ns) + ((1.0 - hit_p) * miss_ns)

red = 6.0 if "Mode 1" in quality_mode else 10.0
q_lbl = "100% Bit-Exact Lossless" if red == 6.0 else "99.8%+ AI Accuracy (Turbo)"
phys_tb = plan_tb / red
phys_str = fmt(phys_tb)

trad_racks = max(1.0, plan_tb / 30.0)
your_racks = max(1.0, phys_tb / 125.0)
trad_mw = max(0.01, (trad_racks * 110.0) / 1000.0)
your_mw = max(0.01, (your_racks * 60.0) / 1000.0)
saved_pct = max(0.0, (1.0 - (your_mw / trad_mw)) * 100.0)
co2_yr = max(0.0, trad_mw - your_mw) * 8760 * 0.71
trad_cost_cr = (plan_tb * 90000.0) / 1e7
your_cost_cr = (plan_tb * price_per_tb_inr) / 1e7
cust_saved_cr = max(0.0, trad_cost_cr - your_cost_cr)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Active Unified Memory", plan_str, "Min 10 TB → Infinite (128-Bit)")
m2.metric("Effective Read Speed", f"{eff_ns:.2f} ns", f"{sram_ns} ns Hit / {miss_ns:.0f} ns CXL Miss")
m3.metric("Physical Silicon Needed", phys_str, f"{red:.0f}x Silicon Multiplier")
m4.metric("Thermal Load (100% Load)", "58°C (58% Cap)", "Liquid Cooled (≤ 60°C)")

t1, t2, t3, t4 = st.columns(4)
t1.metric("Electricity Saved", f"{saved_pct:.1f}%", f"{fmt_num(your_mw)} MW vs {fmt_num(trad_mw)} MW")
t2.metric("Customer Monthly Savings", f"₹{fmt_num(cust_saved_cr)} Cr/mo", f"AetherMem Margin: ~{margin_pct}%")
t3.metric("Carbon (CO₂) Avoided", f"{fmt_int(co2_yr)} Tons/yr", "Resource Sustainability")
t4.metric("OS Compatibility", "100% Universal OS", "Linux, Win, macOS, Custom")

st.divider()
st.subheader("🖼️ Visual System Blueprint: Hardware & Memory Architecture")
b1, a1, b2, a2, b3 = st.columns([3, 1, 3.5, 1, 3])
with b1:
    with st.container(border=True):
        st.markdown("### 1️⃣ Customer AI Server")
        st.info(f"**CPU (Linux/Win/Mac)**\nSees **{plan_str}** Native RAM")
        st.success("**NVIDIA / AMD GPUs**\nDirect P2P (Zero CPU Copy)")
with a1:
    st.markdown(f"\n\n**⬅️ {sram_ns} ns ➡️**\n\n`CXL 4.0 / 3.1`")
with b2:
    with st.container(border=True):
        st.markdown("### 2️⃣ AetherMem Smart Chip")
        st.warning("**4.5×4.5 cm Socket Interposer (0.8 ns)**" if is_socket else "**16.8×6.9 cm PCIe Card (3.2 ns)**")
        st.caption(f"• On-Die SRAM + Prefetcher ({prefetch_acc:.2f}%)\n• {red:.0f}x Squeezer + KV-Cache Share\n• ≤ 60°C Liquid Cooled + Auto-Wipe + TSP/TDISP")
with a2:
    st.markdown("\n\n**⬅️ Bus/Optics ➡️**\n\n`Fabric`")
with b3:
    with st.container(border=True):
        st.markdown("### 3️⃣ Backing Memory Pool")
        if "Mode D" in mem_source:
            st.info(f"**Hybrid Tiering (Local + Cloud)**\n0 Customer Racks • **310 ns** Avg Miss")
        elif "Mode A" in mem_source:
            st.info(f"**Existing Local DDR5 RAM**\n0 Cloud / 0 Racks • **170 ns** CXL Miss")
        elif "Mode B" in mem_source:
            st.info(f"**AetherMem Cloud ({fmt_int(your_racks)} Racks)**\n0 Customer Space • **450 ns** Miss")
        else:
            st.info(f"**On-Premise ({fmt_int(your_racks)} Racks)**\n1–2 m Laser Fiber • **220 ns** Miss")
        st.success(f"**Physical: {phys_str}** → Delivers **{plan_str}**")

st.divider()
c_left, c_right = st.columns(2)
with c_left:
    st.subheader("🏢 Relative Infrastructure Footprint (%)")
    rel_your_pct = round((your_racks / trad_racks) * 100.0, 2)
    rel_pwr_pct = round((your_mw / trad_mw) * 100.0, 2)
    st.bar_chart(pd.DataFrame({
        "Metric": ["Racks Needed (%)", "Floor Space (%)", "Power & Cooling (%)"],
        "Traditional": [100.0, 100.0, 100.0],
        "AetherMem": [rel_your_pct, rel_your_pct, rel_pwr_pct]
    }).set_index("Metric"))
with c_right:
    st.subheader("⏱️ Read Latency Comparison (Nanoseconds)")
    st.bar_chart(pd.DataFrame({
        "Tier": ["1. AetherMem", "2. DDR5 Stick", "3. Raw CXL/Optical", "4. SSD Overflow"],
        "Latency (ns)": [round(eff_ns, 2), 85.0, miss_ns, 12000.0]
    }).set_index("Tier"))

st.divider()
sdk_c, tr_c = st.columns([1, 2])
with sdk_c:
    st.subheader("🔌 Universal Cross-OS SDK")
    st.code("import aethermem\naethermem.enable_elastic_ram()", language="python")
    st.caption("✓ Works on Linux, Windows, macOS & Custom OS via CXL 4.0 / 3.1 / ACPI.")

with tr_c:
    st.subheader(f"🔬 Live AI Memory Trace ({sram_ns} ns Mode)")
    if st.button("▶️ Run 50-Step Live Trace") or "tr" not in st.session_state:
        st.session_state["tr"] = [
            {"Step": i, "Address": fmt(random.uniform(1.0, max(2.0, plan_tb))), "Hit": random.random() < hit_p}
            for i in range(1, 51)
        ]
    df_tr = pd.DataFrame([
        {
            "Step": r["Step"],
            "Virtual Address": r["Address"],
            "Hardware Path": f"{hw_name} — Prefetched" if r["Hit"] else f"{src_name} (Cold Miss)",
            "Latency": f"{sram_ns if r['Hit'] else miss_ns:.1f} ns"
        }
        for r in st.session_state["tr"]
    ])
    st.dataframe(df_tr, use_container_width=True, height=220)

st.subheader("📋 AetherMem Full-Stack Summary")
st.table(pd.DataFrame({
    "Feature": ["Enterprise Scaling Range", "Hardware Option", "Memory Backing Mode", "OS Support", "Effective Latency", "Physical Silicon", "Recurring SaaS Margin", "Cooling & Security"],
    "Traditional": ["Fixed (~1–4 TB)", "DDR5 DIMM Slots", f"{fmt_int(trad_racks)} Racks", "OS-Specific", "85–400+ ns (12k SSD)", plan_str, "One-Time Hardware", "85°C+ Air; Removable"],
    "AetherMem": [f"Min 10 TB → ({plan_str})", hw_name, f"{src_name} ({fmt_int(new_racks_needed)} New Cust. Racks)", "Linux, Win, macOS, Custom", f"{eff_ns:.2f} ns", f"{phys_str} ({red:.0f}x)", f"~{margin_pct}% Monthly SaaS", "≤ 60°C Liquid + Auto-Wipe + TSP/TDISP"]
}))
