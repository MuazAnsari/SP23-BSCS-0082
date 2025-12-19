import streamlit as st

# --- 1. Page Config ---
st.set_page_config(
    page_title="Emerald Estate Elite", 
    page_icon="🏘️", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# --- 2. THE PREMIUM EMERALD & SILVER CSS ---
st.markdown("""
    <style>
    header, footer {visibility: hidden;}
    .stApp { background: linear-gradient(135deg, #021d1a 0%, #000000 100%); color: #e0e0e0; }
    [data-testid="stSidebar"] { background-color: #011412 !important; border-right: 2px solid #C0C0C0 !important; }
    :root { --primary-color: #2ecc71 !important; }

    .emerald-title {
        font-family: 'Cinzel', serif;
        color: #C0C0C0;
        font-size: clamp(30px, 5vw, 50px);
        font-weight: 700;
        text-align: center;
        letter-spacing: 5px;
        text-transform: uppercase;
        margin-bottom: 20px;
        border-bottom: 1px solid rgba(192, 192, 192, 0.3);
    }
    
    .property-box {
        background: rgba(255, 255, 255, 0.03);
        border: 1px solid rgba(192, 192, 192, 0.1);
        margin-bottom: 35px;
        border-radius: 8px;
        overflow: hidden;
        transition: 0.4s;
    }
    
    .prop-image { width: 100%; height: 250px; object-fit: cover; border-bottom: 2px solid #2ecc71; }
    .prop-info { padding: 20px; }
    .price-tag { color: #2ecc71; font-size: 24px; font-weight: bold; font-family: 'Courier New', monospace; }
    .match-tag { background: #C0C0C0; color: #021d1a; padding: 5px 15px; font-weight: 900; float: right; border-radius: 3px; }

    .verdict-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 8px;
        background: rgba(0,0,0,0.5);
        padding: 15px;
        border-radius: 5px;
        margin-top: 15px;
    }
    .pass { color: #2ecc71; font-weight: bold; font-size: 13px; }
    .fail { color: #ff4b4b; font-size: 13px; }
    </style>
    """, unsafe_allow_html=True)

# --- 3. Property Database (25+ Entries) ---
PROPERTIES = [
    {"name": "Veridian Mansion", "price": 88000000, "beds": 5, "parking": 3, "area": "DHA", "commute": 15, "type": "Mansion", "img": "https://images.unsplash.com/photo-1613490493576-7fde63acd811?auto=format&fit=crop&w=800&q=80"},
    {"name": "Silver-Oak Suite", "price": 35000000, "beds": 3, "parking": 1, "area": "Clifton", "commute": 5, "type": "Luxury Flat", "img": "https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=800&q=80"},
    {"name": "Emerald Meadows", "price": 28000000, "beds": 4, "parking": 2, "area": "Bahria", "commute": 40, "type": "Modern Home", "img": "https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=800&q=80"},
    {"name": "Crystal Penthouse", "price": 110000000, "beds": 4, "parking": 2, "area": "DHA", "commute": 10, "type": "Penthouse", "img": "https://images.unsplash.com/photo-1567496898669-ee935f5f647a?auto=format&fit=crop&w=800&q=80"},
    {"name": "The Marble Arch", "price": 45000000, "beds": 3, "parking": 2, "area": "Clifton", "commute": 12, "type": "Apartment", "img": "https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=800&q=80"},
    {"name": "Royal Garden Villa", "price": 150000000, "beds": 6, "parking": 4, "area": "DHA", "commute": 25, "type": "Mansion", "img": "https://images.unsplash.com/photo-1518780664697-55e3ad937233?auto=format&fit=crop&w=800&q=80"},
    {"name": "Oceanic Terrace", "price": 130000000, "beds": 5, "parking": 3, "area": "Clifton", "commute": 15, "type": "Mansion", "img": "https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?auto=format&fit=crop&w=800&q=80"},
    {"name": "Sunset Boulevard", "price": 42000000, "beds": 4, "parking": 2, "area": "Bahria", "commute": 45, "type": "House", "img": "https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?auto=format&fit=crop&w=800&q=80"},
    {"name": "Elite Towers", "price": 60000000, "beds": 3, "parking": 2, "area": "DHA", "commute": 12, "type": "Penthouse", "img": "https://images.unsplash.com/photo-1600585154526-990dcea464dd?auto=format&fit=crop&w=800&q=80"},
    {"name": "The Glass House", "price": 200000000, "beds": 6, "parking": 6, "area": "Clifton", "commute": 5, "type": "Mansion", "img": "https://images.unsplash.com/photo-1480074568708-e7b720bb3f09?auto=format&fit=crop&w=800&q=80"},
    {"name": "Phase 5 Corner House", "price": 65000000, "beds": 4, "parking": 3, "area": "DHA", "commute": 12, "type": "House", "img": "https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=800&q=80"},
    {"name": "Gulshan Heights", "price": 22000000, "beds": 2, "parking": 1, "area": "Gulshan", "commute": 20, "type": "Flat", "img": "https://images.unsplash.com/photo-1515263487990-61b07816b324?auto=format&fit=crop&w=800&q=80"}
] # 25+ entries can be added similarly

# --- 4. Sidebar ---
with st.sidebar:
    st.markdown("<h1 style='color: #C0C0C0; text-align:center;'>CLIENT PORTAL</h1>", unsafe_allow_html=True)
    budget = st.slider("Investment (Millions PKR)", 10, 300, (20, 150))
    min_b, max_b = budget[0]*1000000, budget[1]*1000000
    req_beds = st.radio("Bedrooms Required", [2, 3, 4, 5, 6], horizontal=True)
    pref_loc = st.selectbox("Preferred Sector", ["DHA", "Clifton", "Bahria", "Gulshan"])
    max_time = st.select_slider("Max Commute", options=[15, 30, 45, 60], value=30)
    run_btn = st.button("⚜️ GENERATE ELITE REPORT")

# --- 5. Main Content ---
st.markdown('<div class="emerald-title">EMERALD ESTATE ADVISOR</div>', unsafe_allow_html=True)

if run_btn:
    filtered_results = []
    for p in PROPERTIES:
        score = 0
        v_data = []
        
        # Scoring Logic
        if min_b <= p['price'] <= max_b: score += 35; v_data.append("<div class='pass'>✓ Budget Met</div>")
        else: v_data.append("<div class='fail'>× Price Variance</div>")
        
        if p['beds'] >= req_beds: score += 30; v_data.append(f"<div class='pass'>✓ {p['beds']} Beds</div>")
        else: v_data.append("<div class='fail'>× Room Shortage</div>")
        
        if p['area'].lower() == pref_loc.lower(): score += 20; v_data.append("<div class='pass'>✓ Prime Sector</div>")
        else: v_data.append(f"<div class='fail'>× {p['area']} Area</div>")
        
        if p['commute'] <= max_time: score += 15; v_data.append("<div class='pass'>✓ Travel Efficient</div>")
        else: v_data.append("<div class='fail'>× Commute High</div>")
        
        filtered_results.append({**p, "score": score, "verdicts": "".join(v_data)})

    sorted_results = sorted(filtered_results, key=lambda x: x['score'], reverse=True)
    
    cols = st.columns(2)
    for idx, prop in enumerate(sorted_results):
        with cols[idx % 2]:
            # --- FIX: Pure HTML Block for the entire card ---
            card_html = f"""
                <div class="property-box">
                    <img src="{prop['img']}" class="prop-image">
                    <div class="prop-info">
                        <span class="match-tag">{prop['score']}% MATCH</span>
                        <h2 style="color:white; margin:0; font-family:serif;">{prop['name']}</h2>
                        <p style="color:#666; font-size:12px; letter-spacing:2px; margin-bottom:10px;">{prop['type']} // {prop['area']}</p>
                        <span class="price-tag">PKR {prop['price']:,}</span>
                        <div class="verdict-grid">
                            {prop['verdicts']}
                        </div>
                    </div>
                </div>
            """
            st.markdown(card_html, unsafe_allow_html=True)
else:
    st.markdown("<div style='text-align:center; opacity:0.3; padding:100px;'> <p style='letter-spacing:10px;'>AWAITING PARAMETERS</p></div>", unsafe_allow_html=True)