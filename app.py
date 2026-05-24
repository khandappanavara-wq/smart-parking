import streamlit as st
import json
from datetime import datetime, timedelta
import random
import string

# ─── PAGE CONFIG ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="SmartPark – Parking Management System",
    page_icon="🅿️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ─── CUSTOM CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }

.main { background: #0a0e1a; }
[data-testid="stAppViewContainer"] { background: #0a0e1a; color: #e8edf5; }
[data-testid="stHeader"] { background: #111827; border-bottom: 1px solid #1f2d45; }
section[data-testid="stSidebar"] { background: #111827; }

/* Metric cards */
[data-testid="metric-container"] {
    background: #111827;
    border: 1px solid #1f2d45;
    border-radius: 12px;
    padding: 16px;
}
[data-testid="metric-container"] label { color: #6b7a99 !important; font-size: 11px !important; text-transform: uppercase; letter-spacing: 1px; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { font-family: 'Space Mono', monospace; font-size: 28px !important; color: #00d4aa !important; }

/* Tabs */
[data-baseweb="tab-list"] { background: #111827; border-bottom: 1px solid #1f2d45; gap: 0; }
[data-baseweb="tab"] { background: transparent; color: #6b7a99; border-bottom: 2px solid transparent; padding: 10px 20px; font-size: 14px; font-weight: 500; }
[aria-selected="true"][data-baseweb="tab"] { color: #00d4aa !important; border-bottom: 2px solid #00d4aa !important; background: transparent !important; }

/* Buttons */
.stButton > button {
    background: #00d4aa;
    color: #0a0e1a;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    font-size: 13px;
    padding: 10px 20px;
    transition: .2s;
}
.stButton > button:hover { background: #00bfa0; color: #0a0e1a; border: none; }

/* Inputs */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    background: #1a2236 !important;
    border: 1px solid #1f2d45 !important;
    border-radius: 8px !important;
    color: #e8edf5 !important;
    font-size: 13px;
}
.stTextInput > div > div > input:focus { border-color: #00d4aa !important; }

/* Dataframe */
[data-testid="stDataFrame"] { border: 1px solid #1f2d45; border-radius: 10px; overflow: hidden; }
.dataframe { background: #111827 !important; color: #e8edf5 !important; }

/* Success / Error */
.stSuccess { background: #0d2b1f; border: 1px solid #166534; border-radius: 8px; color: #4ade80; }
.stError   { background: #2d1818; border: 1px solid #7f1d1d; border-radius: 8px; color: #f87171; }
.stInfo    { background: #0c1f3a; border: 1px solid #1e40af; border-radius: 8px; color: #93c5fd; }
.stWarning { background: #2d1f00; border: 1px solid #854f0b; border-radius: 8px; color: #fcd34d; }

/* Slot grid */
.slot-grid { display: flex; flex-wrap: wrap; gap: 8px; margin: 8px 0 16px; }
.slot-box {
    padding: 10px 12px;
    border-radius: 8px;
    text-align: center;
    min-width: 70px;
    font-family: 'Space Mono', monospace;
    font-size: 12px;
    font-weight: 700;
    cursor: pointer;
    border: 1px solid;
}
.slot-available { background: #0d2b1f; border-color: #166534; color: #4ade80; }
.slot-booked    { background: #2d1818; border-color: #7f1d1d; color: #f87171; cursor: not-allowed; }
.slot-selected  { background: #0a2a25; border-color: #00d4aa; color: #00d4aa; box-shadow: 0 0 0 2px #00d4aa40; }

/* Section header */
.sec-header { font-family: 'DM Sans', sans-serif; font-size: 22px; font-weight: 600; color: #e8edf5; margin-bottom: 4px; }
.sec-sub    { font-size: 13px; color: #6b7a99; margin-bottom: 20px; }

/* Activity item */
.act-item { display: flex; gap: 10px; padding: 8px 0; border-bottom: 1px solid #1f2d4530; }
.act-dot  { width: 8px; height: 8px; border-radius: 50%; margin-top: 5px; flex-shrink: 0; }
.act-book { background: #22c55e; }
.act-exit { background: #ff6b35; }
.act-text { font-size: 13px; color: #e8edf5; }
.act-time { font-size: 10px; color: #6b7a99; margin-top: 2px; }

/* Zone label */
.zone-label { font-size: 10px; text-transform: uppercase; letter-spacing: 1px; color: #6b7a99; margin: 12px 0 6px; }

/* Fee box */
.fee-box { background: #1a2236; border: 1px solid #1f2d45; border-radius: 8px; padding: 12px 16px; display: flex; justify-content: space-between; align-items: center; margin: 12px 0; }
.fee-val  { font-family: 'Space Mono', monospace; font-size: 22px; color: #00d4aa; font-weight: 700; }
.fee-lbl  { font-size: 11px; color: #6b7a99; text-transform: uppercase; letter-spacing: .5px; }
.fee-calc { font-size: 11px; color: #6b7a99; margin-top: 2px; }

/* Badge */
.badge { display: inline-block; padding: 3px 8px; border-radius: 20px; font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: .3px; }
.badge-active    { background: #0d2b1f; color: #4ade80; border: 1px solid #166534; }
.badge-completed { background: #1a1a3e; color: #818cf8; border: 1px solid #4338ca; }
.badge-car   { background: #1e1b4b; color: #a5b4fc; }
.badge-bike  { background: #1a2e1a; color: #86efac; }
.badge-truck { background: #2d1f00; color: #fcd34d; }

/* Divider */
hr { border-color: #1f2d45; margin: 20px 0; }

/* Logo bar */
.logo-bar {
    background: #111827;
    border-bottom: 1px solid #1f2d45;
    padding: 14px 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 20px;
    border-radius: 10px;
}
.logo-icon { font-size: 28px; margin-right: 10px; }
.logo-title { font-family: 'Space Mono', monospace; font-size: 16px; font-weight: 700; color: #e8edf5; }
.logo-sub   { font-size: 11px; color: #6b7a99; }
</style>
""", unsafe_allow_html=True)

# ─── STATE INIT ───────────────────────────────────────────────────────────────
RATES = {"Car": 20, "Bike": 10, "Truck": 35}
SLOT_EMOJIS = {"Car": "🚗", "Bike": "🏍️", "Truck": "🚛"}

def gen_slots():
    slots = {}
    for i in range(1, 11):
        sid = f"A{i}"
        slots[sid] = {"id": sid, "zone": "A", "type": "Car", "status": "available", "user": None, "booking_id": None}
    for i in range(1, 11):
        sid = f"B{i}"
        slots[sid] = {"id": sid, "zone": "B", "type": "Bike", "status": "available", "user": None, "booking_id": None}
    return slots

def gen_id():
    return "BK" + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))

if "slots" not in st.session_state:
    st.session_state.slots = gen_slots()
if "bookings" not in st.session_state:
    st.session_state.bookings = []
if "activity" not in st.session_state:
    st.session_state.activity = []
if "selected_slot" not in st.session_state:
    st.session_state.selected_slot = None

def add_activity(msg, atype="book"):
    st.session_state.activity.insert(0, {"msg": msg, "type": atype, "time": datetime.now().isoformat()})
    st.session_state.activity = st.session_state.activity[:50]

def fmt_time(iso):
    try:
        return datetime.fromisoformat(iso).strftime("%d %b %Y %I:%M %p")
    except:
        return iso

def get_stats():
    slots = st.session_state.slots
    avail = sum(1 for s in slots.values() if s["status"] == "available")
    occ   = sum(1 for s in slots.values() if s["status"] == "booked")
    rev   = sum(b.get("fee", 0) for b in st.session_state.bookings)
    return avail, occ, rev

# ─── HEADER ───────────────────────────────────────────────────────────────────
avail, occ, rev = get_stats()
st.markdown(f"""
<div class="logo-bar">
  <div style="display:flex;align-items:center">
    <span class="logo-icon">🅿️</span>
    <div>
      <div class="logo-title">SMARTPARK</div>
      <div class="logo-sub">Parking Reservation & Management System</div>
    </div>
  </div>
  <div style="display:flex;gap:24px;text-align:right">
    <div><div style="font-family:'Space Mono',monospace;font-size:16px;color:#00d4aa;font-weight:700">{avail}</div><div style="font-size:10px;color:#6b7a99;text-transform:uppercase;letter-spacing:.5px">Available</div></div>
    <div><div style="font-family:'Space Mono',monospace;font-size:16px;color:#ff6b35;font-weight:700">{occ}</div><div style="font-size:10px;color:#6b7a99;text-transform:uppercase;letter-spacing:.5px">Occupied</div></div>
    <div><div style="font-family:'Space Mono',monospace;font-size:16px;color:#f59e0b;font-weight:700">₹{rev}</div><div style="font-size:10px;color:#6b7a99;text-transform:uppercase;letter-spacing:.5px">Revenue</div></div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─── TABS ─────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["📊  Dashboard", "🅿️  Book Slot", "📋  Records", "⚙️  Admin"])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown('<div class="sec-header">Parking Overview</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="sec-sub">{datetime.now().strftime("%A, %d %B %Y")}</div>', unsafe_allow_html=True)

    avail, occ, rev = get_stats()
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🅿️ Total Slots", len(st.session_state.slots))
    c2.metric("✅ Available",   avail)
    c3.metric("🔴 Occupied",   occ)
    c4.metric("💰 Revenue",    f"₹{rev}")

    st.markdown("<hr>", unsafe_allow_html=True)
    col_map, col_act = st.columns([1.4, 1])

    with col_map:
        st.markdown("#### 🗺️ Live Slot Map")
        zone_a = [s for s in st.session_state.slots.values() if s["zone"] == "A"]
        zone_b = [s for s in st.session_state.slots.values() if s["zone"] == "B"]

        st.markdown('<div class="zone-label">Zone A — Cars</div>', unsafe_allow_html=True)
        cols_a = st.columns(5)
        for i, slot in enumerate(zone_a):
            css = "slot-booked" if slot["status"] == "booked" else "slot-available"
            label = f"🚗 {slot['id']}\n{'Booked' if slot['status']=='booked' else 'Free'}"
            cols_a[i % 5].markdown(f'<div class="slot-box {css}">{slot["id"]}<br><span style="font-size:9px;font-weight:400">{"🔴 Booked" if slot["status"]=="booked" else "🟢 Free"}</span></div>', unsafe_allow_html=True)

        st.markdown('<div class="zone-label" style="margin-top:16px">Zone B — Bikes</div>', unsafe_allow_html=True)
        cols_b = st.columns(5)
        for i, slot in enumerate(zone_b):
            css = "slot-booked" if slot["status"] == "booked" else "slot-available"
            cols_b[i % 5].markdown(f'<div class="slot-box {css}">{slot["id"]}<br><span style="font-size:9px;font-weight:400">{"🔴 Booked" if slot["status"]=="booked" else "🟢 Free"}</span></div>', unsafe_allow_html=True)

    with col_act:
        st.markdown("#### 📈 Recent Activity")
        if not st.session_state.activity:
            st.markdown('<div style="font-size:13px;color:#6b7a99;padding:20px 0">No activity yet</div>', unsafe_allow_html=True)
        else:
            acts_html = ""
            for a in st.session_state.activity[:12]:
                dot_class = "act-book" if a["type"] == "book" else "act-exit"
                t = fmt_time(a["time"])
                acts_html += f'<div class="act-item"><div class="act-dot {dot_class}"></div><div><div class="act-text">{a["msg"]}</div><div class="act-time">{t}</div></div></div>'
            st.markdown(f'<div style="max-height:360px;overflow-y:auto">{acts_html}</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — BOOK SLOT
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown('<div class="sec-header">Book a Parking Slot</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Register your vehicle and reserve a spot</div>', unsafe_allow_html=True)

    col_form, col_slots = st.columns(2)

    with col_form:
        st.markdown("#### 👤 User & Vehicle Details")
        b_name    = st.text_input("Full Name",       placeholder="e.g. Arjun Mehta",   key="b_name")
        b_phone   = st.text_input("Phone Number",    placeholder="e.g. 9876543210",    key="b_phone")
        b_vehicle = st.text_input("Vehicle Number",  placeholder="e.g. KA01AB1234",    key="b_vehicle")
        b_type    = st.selectbox("Vehicle Type",     ["Car", "Bike", "Truck"],          key="b_type")
        b_hours   = st.number_input("Duration (Hours)", min_value=1, max_value=24, value=2, step=1, key="b_hours")

        rate   = RATES[b_type]
        fee    = rate * b_hours
        st.markdown(f"""
        <div class="fee-box">
            <div>
                <div class="fee-lbl">Estimated Fee</div>
                <div class="fee-calc">₹{rate}/hr × {b_hours} hr{"s" if b_hours > 1 else ""}</div>
            </div>
            <div class="fee-val">₹{fee}</div>
        </div>
        """, unsafe_allow_html=True)

        if st.button("✅ Confirm Booking", use_container_width=True, key="confirm_book"):
            errors = []
            if not b_name.strip():      errors.append("Full Name is required")
            if not b_phone.strip():     errors.append("Phone Number is required")
            elif not b_phone.strip().isdigit() or len(b_phone.strip()) != 10:
                errors.append("Enter a valid 10-digit phone number")
            if not b_vehicle.strip():   errors.append("Vehicle Number is required")
            if not st.session_state.selected_slot:
                errors.append("Please select a parking slot from the map on the right")
            else:
                slot = st.session_state.slots.get(st.session_state.selected_slot)
                if slot and slot["status"] == "booked":
                    errors.append("Selected slot is no longer available")
                    st.session_state.selected_slot = None

            if errors:
                for e in errors:
                    st.error(f"⚠️ {e}")
            else:
                now  = datetime.now()
                exit_t = now + timedelta(hours=int(b_hours))
                bid  = gen_id()
                slot = st.session_state.slots[st.session_state.selected_slot]
                slot["status"]     = "booked"
                slot["user"]       = b_name.strip()
                slot["booking_id"] = bid

                st.session_state.bookings.append({
                    "id":      bid,
                    "name":    b_name.strip(),
                    "phone":   b_phone.strip(),
                    "vehicle": b_vehicle.strip().upper(),
                    "type":    b_type,
                    "slot":    st.session_state.selected_slot,
                    "entry":   now.isoformat(),
                    "exit":    exit_t.isoformat(),
                    "fee":     fee,
                    "status":  "Active"
                })
                add_activity(f"{b_name.strip()} booked slot {st.session_state.selected_slot} ({b_vehicle.strip().upper()})", "book")
                booked_slot = st.session_state.selected_slot
                st.session_state.selected_slot = None
                st.success(f"✅ Booking confirmed! **ID: {bid}** — Slot {booked_slot} — Fee ₹{fee}")
                st.rerun()

    with col_slots:
        st.markdown("#### 🅿️ Select a Slot")
        st.markdown("""
        <div style="display:flex;gap:16px;font-size:11px;margin-bottom:10px">
            <span><span style="color:#4ade80">■</span> Available</span>
            <span><span style="color:#f87171">■</span> Occupied</span>
            <span><span style="color:#00d4aa">■</span> Selected</span>
        </div>
        """, unsafe_allow_html=True)

        zone_a_slots = [s for s in st.session_state.slots.values() if s["zone"] == "A"]
        zone_b_slots = [s for s in st.session_state.slots.values() if s["zone"] == "B"]

        st.markdown('<div class="zone-label">Zone A — Cars</div>', unsafe_allow_html=True)
        row_cols_a = st.columns(5)
        for i, slot in enumerate(zone_a_slots):
            with row_cols_a[i % 5]:
                is_sel = st.session_state.selected_slot == slot["id"]
                css    = "slot-selected" if is_sel else ("slot-booked" if slot["status"] == "booked" else "slot-available")
                st.markdown(f'<div class="slot-box {css}">{slot["id"]}<br><span style="font-size:9px;font-weight:400">{"✓ Sel" if is_sel else ("🔴" if slot["status"]=="booked" else "🟢 Free")}</span></div>', unsafe_allow_html=True)
                if slot["status"] == "available":
                    if st.button(slot["id"], key=f"sel_{slot['id']}", help=f"Select slot {slot['id']}"):
                        st.session_state.selected_slot = slot["id"]
                        st.rerun()

        st.markdown('<div class="zone-label" style="margin-top:12px">Zone B — Bikes</div>', unsafe_allow_html=True)
        row_cols_b = st.columns(5)
        for i, slot in enumerate(zone_b_slots):
            with row_cols_b[i % 5]:
                is_sel = st.session_state.selected_slot == slot["id"]
                css    = "slot-selected" if is_sel else ("slot-booked" if slot["status"] == "booked" else "slot-available")
                st.markdown(f'<div class="slot-box {css}">{slot["id"]}<br><span style="font-size:9px;font-weight:400">{"✓ Sel" if is_sel else ("🔴" if slot["status"]=="booked" else "🟢 Free")}</span></div>', unsafe_allow_html=True)
                if slot["status"] == "available":
                    if st.button(slot["id"], key=f"sel_{slot['id']}", help=f"Select slot {slot['id']}"):
                        st.session_state.selected_slot = slot["id"]
                        st.rerun()

        sel = st.session_state.selected_slot
        if sel:
            st.markdown(f'<div style="margin-top:10px;padding:10px 12px;background:#1a2236;border-radius:8px;font-size:13px;color:#6b7a99">Selected: <span style="color:#00d4aa;font-family:monospace;font-weight:700">{sel}</span></div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="margin-top:10px;padding:10px 12px;background:#1a2236;border-radius:8px;font-size:13px;color:#6b7a99">Selected: <span style="color:#6b7a99">None</span></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — RECORDS
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="sec-header">Parking Records</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">All bookings and history</div>', unsafe_allow_html=True)

    fc1, fc2 = st.columns([1, 1])
    with fc1:
        f_status = st.selectbox("Filter by Status", ["All", "Active", "Completed"], key="f_status")
    with fc2:
        f_type   = st.selectbox("Filter by Type",   ["All", "Car", "Bike", "Truck"], key="f_type")

    data = list(reversed(st.session_state.bookings))
    if f_status != "All":
        data = [b for b in data if b["status"] == f_status]
    if f_type != "All":
        data = [b for b in data if b["type"] == f_type]

    if not data:
        st.info("📭 No bookings found. Go to **Book Slot** to create one.")
    else:
        for b in data:
            with st.container():
                rc1, rc2, rc3, rc4, rc5, rc6 = st.columns([1.2, 1.5, 1.2, 0.8, 1.2, 1])
                rc1.markdown(f'<span style="font-family:monospace;font-size:11px;color:#6b7a99">{b["id"]}</span><br><span style="font-size:12px;font-weight:500;color:#e8edf5">{b["name"]}</span>', unsafe_allow_html=True)
                rc2.markdown(f'<span style="font-family:monospace;font-size:12px;color:#e8edf5">{b["vehicle"]}</span><br><span style="font-size:11px;color:#6b7a99">{b["phone"]}</span>', unsafe_allow_html=True)
                rc3.markdown(f'<span style="font-size:11px;color:#6b7a99">Entry:</span> <span style="font-size:11px">{fmt_time(b["entry"])}</span><br><span style="font-size:11px;color:#6b7a99">Exit:</span> <span style="font-size:11px">{fmt_time(b["exit"])}</span>', unsafe_allow_html=True)
                rc4.markdown(f'<span style="font-family:Space Mono,monospace;font-size:15px;color:#00d4aa;font-weight:700">₹{b["fee"]}</span><br><span style="font-size:10px;color:#6b7a99">{b["type"]} · {b["slot"]}</span>', unsafe_allow_html=True)
                badge_class = "badge-active" if b["status"] == "Active" else "badge-completed"
                rc5.markdown(f'<span class="badge {badge_class}">{b["status"]}</span>', unsafe_allow_html=True)
                if b["status"] == "Active":
                    if rc6.button("Check Out", key=f"co_{b['id']}"):
                        b["status"] = "Completed"
                        b["exit"]   = datetime.now().isoformat()
                        slot = st.session_state.slots.get(b["slot"])
                        if slot:
                            slot["status"]     = "available"
                            slot["user"]       = None
                            slot["booking_id"] = None
                        add_activity(f"{b['name']} checked out from slot {b['slot']}", "exit")
                        st.success(f"✅ {b['name']} checked out from {b['slot']}")
                        st.rerun()
                st.markdown('<hr style="margin:6px 0;border-color:#1f2d4520">', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4 — ADMIN
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown('<div class="sec-header">Admin Panel</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Manage slots, users and system settings</div>', unsafe_allow_html=True)

    acol1, acol2 = st.columns(2)

    with acol1:
        st.markdown("#### 📊 Analytics Summary")
        completed = sum(1 for b in st.session_state.bookings if b["status"] == "Completed")
        active    = sum(1 for b in st.session_state.bookings if b["status"] == "Active")
        total_rev = sum(b.get("fee", 0) for b in st.session_state.bookings)
        type_counts = {}
        for b in st.session_state.bookings:
            type_counts[b["type"]] = type_counts.get(b["type"], 0) + 1

        m1, m2 = st.columns(2)
        m1.metric("Total Bookings", len(st.session_state.bookings))
        m2.metric("Active Now",     active)
        m3, m4 = st.columns(2)
        m3.metric("Completed",      completed)
        m4.metric("Total Revenue",  f"₹{total_rev}")
        m5, m6 = st.columns(2)
        m5.metric("🚗 Car Bookings",  type_counts.get("Car", 0))
        m6.metric("🏍️ Bike Bookings", type_counts.get("Bike", 0))

    with acol2:
        st.markdown("#### 🔧 System Controls")
        st.markdown("<br>", unsafe_allow_html=True)

        if st.button("➕ Add New Slot", use_container_width=True, key="add_slot"):
            zone  = random.choice(["A", "B"])
            types = {"A": "Car", "B": "Bike"}
            count = sum(1 for s in st.session_state.slots if s.startswith(zone))
            new_id = f"{zone}{count + 1}"
            st.session_state.slots[new_id] = {
                "id": new_id, "zone": zone, "type": types[zone],
                "status": "available", "user": None, "booking_id": None
            }
            add_activity(f"Admin added new slot {new_id} in Zone {zone}", "book")
            st.success(f"✅ New slot {new_id} added to Zone {zone}")
            st.rerun()

        if st.button("🗑️ Clear Completed Records", use_container_width=True, key="clear_comp"):
            before = len(st.session_state.bookings)
            st.session_state.bookings = [b for b in st.session_state.bookings if b["status"] == "Active"]
            cleared = before - len(st.session_state.bookings)
            add_activity(f"Admin cleared {cleared} completed records", "exit")
            st.success(f"✅ Cleared {cleared} completed records")
            st.rerun()

        if st.button("⚠️ Reset Entire System", use_container_width=True, key="reset_sys"):
            st.session_state.slots         = gen_slots()
            st.session_state.bookings      = []
            st.session_state.activity      = []
            st.session_state.selected_slot = None
            st.warning("🔄 System has been reset to default state")
            st.rerun()

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown("#### 🗃️ Slot Management")

    for slot in st.session_state.slots.values():
        sc1, sc2, sc3, sc4, sc5, sc6 = st.columns([0.8, 0.8, 0.8, 1, 1.5, 1])
        css = "color:#00d4aa;font-family:monospace;font-weight:700"
        sc1.markdown(f'<span style="{css}">{slot["id"]}</span>', unsafe_allow_html=True)
        sc2.markdown(f'Zone {slot["zone"]}', unsafe_allow_html=True)
        sc3.markdown(f'<span class="badge badge-{slot["type"].lower()}">{slot["type"]}</span>', unsafe_allow_html=True)
        badge = "badge-active" if slot["status"] == "available" else "badge-completed"
        label = "Available" if slot["status"] == "available" else "Booked"
        sc4.markdown(f'<span class="badge {badge}">{label}</span>', unsafe_allow_html=True)
        sc5.markdown(f'<span style="font-size:12px;color:#6b7a99">{slot["user"] or "—"}</span>', unsafe_allow_html=True)
        if slot["status"] == "booked":
            if sc6.button("Force Release", key=f"rel_{slot['id']}"):
                bid = slot["booking_id"]
                for b in st.session_state.bookings:
                    if b["id"] == bid:
                        b["status"] = "Completed"
                slot["status"]     = "available"
                slot["user"]       = None
                slot["booking_id"] = None
                add_activity(f"Admin force-released slot {slot['id']}", "exit")
                st.success(f"✅ Slot {slot['id']} released")
                st.rerun()
        st.markdown('<hr style="margin:4px 0;border-color:#1f2d4510">', unsafe_allow_html=True)
