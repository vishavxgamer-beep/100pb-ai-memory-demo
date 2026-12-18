import streamlit as st
import pandas as pd
import random
import time

# --- PAGE SETUP ---
st.set_page_config(page_title="100 PB Elastic AI Memory Architecture", layout="wide")

st.title("⚡ Elastic 100 PB Unified AI Memory & Smart Co-Processor")
st.markdown(
    "**Interactive Architecture Simulator:** Demonstrates how **Hardware Compression + Deduplication**, "
    "**Optical Rack Pooling**, and a **3.2 ns On-Die SRAM Tensor Prefetcher** deliver up to **100 PB** of "
    "memory at **3–4 ns effective speed** while cutting space and power by **85%+**."
)

st.divider()

# --- SIDEBAR CONTROLS (YOUR PRODUCT FEATURES) ---
st.sidebar.header("🎛️ Subscription & Hardware Controls")

plan_tb = st.sidebar.select_slider(
    "1. Select Customer Memory Plan",
    options=[10, 100, 500, 1000, 5000, 10000, 25000, 50000, 100000],
    value=100000,
    format_func=lambda x: f"{x:,} TB ({x/1000:.2f} PB)" if x >= 1000 else f"{x} TB"
)

quality_mode = st.sidebar.radio(
    "2. Select Data Quality Mode",
    [
        "Mode 1: Pure Lossless (100% Bit-Exact Quality — 6x Reduction)",
        "Mode 2: Turbo AI Mode (Adaptive FP8/INT4 + Lossless — 10x Reduction)"
    ]
)

prefetch_accuracy = st.sidebar.slider(
    "3. AI Tensor Prefetcher Accuracy (%)",
    min_value=90.0,
    max_value=99.95,
    value=99.85,
    step=0.05
)

if st.sidebar.button("⚡ Simulate Instant Plan Unlock"):
    t0 = time.perf_counter_ns()
    _ = plan_tb * 1024
    unlock_ns = max(12, time.perf_counter_ns() - t0)
    st.sidebar.success(f"Unlocked {plan_tb:,} TB ({plan_tb/1000:.2f} PB) in {unlock_ns} ns — Zero Reboot!")

# --- CORE PHYSICS & ARCHITECTURE MATH ---
reduction_factor = 6.0 if "Mode 1" in quality_mode else 10.0
quality_label = "100% Bit-Exact (Zero Loss)" if "Mode 1" in quality_mode else "99.8%+ AI Accuracy (Turbo)"

physical_ram_tb = plan_tb / reduction_factor

# Latency simulation (On-die SRAM = 3.2 ns vs Optical Rack Cold Miss = 450 ns)
sram_ns = 3.2
optical_miss_ns = 450.0
hit_prob = prefetch_accuracy / 100.0
effective_latency_ns = (hit_prob * sram_ns) + ((1.0 - hit_prob) * optical_miss_ns)

# Infrastructure comparison (Traditional ~30 TB/rack @ 110 kW vs Your 125 TB physical/rack @ 60 kW)
trad_racks = max(1, round(plan_tb / 30.0))
your_racks = max(1, round(physical_ram_tb / 125.0))

trad_sqft = trad_racks * 30
your_sqft = your_racks * 30

trad_mw = round((trad_racks * 110.0) / 1000.0, 2)
your_mw = round((your_racks * 60.0) / 1000.0, 2)

space_saved_pct = max(0.0, (1 - (your_sqft / trad_sqft)) * 100)
power_saved_pct = max(0.0, (1 - (your_mw / trad_mw)) * 100)

# --- TOP METRIC CARDS ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Active Unified Memory", f"{plan_tb/1000:.2f} PB" if plan_tb >= 1000 else f"{plan_tb} TB", "Single Address Space")
col2.metric("Effective Read Speed", f"{effective_latency_ns:.2f} ns", f"{prefetch_accuracy:.2f}% SRAM Hit Rate")
col3.metric("Physical RAM Required", f"{physical_ram_tb:,.1f} TB", f"{reduction_factor:.0f}x Data Reduction")
col4.metric("Electricity Saved", f"{power_saved_pct:.1f}%", f"{your_mw} MW vs {trad_mw} MW")

st.divider()

# --- VISUAL CHARTS SECTION ---
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("🏢 Physical Infrastructure Comparison")
    infra_df = pd.DataFrame({
        "Metric": ["Server Racks Needed", "Floor Space (x100 sq. ft.)", "Power & Cooling (MW)"],
        "Traditional AI Infrastructure": [trad_racks, trad_sqft / 100.0, trad_mw],
        "Your 100 PB Optical System": [your_racks, your_sqft / 100.0, your_mw]
    }).set_index("Metric")
    st.bar_chart(infra_df)
    st.caption(f"✅ Cuts building floor space by **{space_saved_pct:.1f}%** ({your_sqft:,} sq. ft. vs {trad_sqft:,} sq. ft.).")

with right_col:
    st.subheader("⏱️ Memory Access Latency Comparison (Lower is Faster)")
    latency_df = pd.DataFrame({
        "Memory Tier": [
            "1. Your Chip (On-Die SRAM + Prefetcher)",
            "2. Standard Server DDR5 RAM Stick",
            "3. Cold Optical Rack Fetch (Cache Miss)",
            "4. Traditional SSD / Network Overflow"
        ],
        "Latency (nanoseconds)": [round(effective_latency_ns, 2), 85.0, 450.0, 12000.0]
    }).set_index("Memory Tier")
    st.bar_chart(latency_df)
    st.caption("✅ Keeps active AI reads in the **3–4 ns zone** even across a **100 PB** unified pool.")

st.divider()

# --- LIVE WORKLOAD TRACE SIMULATOR ---
st.subheader("🔬 Live AI Tensor Read Trace (50 Simulated Memory Requests)")
if st.button("▶️ Run Live AI Inference Memory Trace"):
    trace_rows = []
    for step in range(1, 51):
        is_hit = random.random() < hit_prob
        addr_tb = round(random.uniform(0, plan_tb), 2)
        lat = sram_ns if is_hit else optical_miss_ns
        source = "On-Die SRAM Cache (Prefetched)" if is_hit else "Optical 100 PB Rack Fabric"
        trace_rows.append({
            "Step": step,
            "Virtual Address (TB)": f"{addr_tb:,.2f} TB",
            "Data Source": source,
            "Read Time (ns)": lat
        })
    trace_df = pd.DataFrame(trace_rows)
    st.dataframe(trace_df, use_container_width=True, height=250)

# --- SUMMARY TABLE FOR JUDGES / MENTORS ---
st.subheader("📋 Technical Summary Sheet")
summary_data = pd.DataFrame({
    "Specification": [
        "Selected Quality Mode",
        "Data Precision Guarantee",
        "Total Virtual Memory Capacity",
        "Actual Physical RAM Chips Needed",
        "Server Racks Required",
        "Data Center Floor Space",
        "Total Power & Cooling"
    ],
    "Traditional AI Cluster": [
        "Uncompressed Raw Storage",
        "100% Raw",
        f"{plan_tb:,} TB ({plan_tb/1000:.2f} PB)",
        f"{plan_tb:,} TB",
        f"{trad_racks:,} Racks",
        f"{trad_sqft:,} sq. ft.",
        f"{trad_mw} MW"
    ],
    "Your Custom Architecture": [
        quality_mode.split(":")[0],
        quality_label,
        f"{plan_tb:,} TB ({plan_tb/1000:.2f} PB)",
        f"{physical_ram_tb:,.1f} TB",
        f"{your_racks:,} Racks",
        f"{your_sqft:,} sq. ft.",
        f"{your_mw} MW"
    ]
})
st.table(summary_data)
