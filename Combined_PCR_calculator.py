import streamlit as st
import pandas as pd

# ============================================================
# PART 1: NAS SOP Calculator (Microbiology & Biofilm)
# ============================================================

def calc_powder(g_per_liter: float, volume_ml: float) -> float:
    """Calculate grams of powder needed for a given volume (ml)."""
    return g_per_liter * (volume_ml / 1000.0)

def run_nas_calculations(params):
    num_farms = params["num_farms"]
    samples_per_farm = params["samples_per_farm"]
    safety_factor = params["safety_factor"]
    num_ast_isolates = params["num_ast_isolates"]
    num_biofilm_isolates = params["num_biofilm_isolates"]
    biofilm_replicates = params["biofilm_replicates"]
    num_dna_isolates = params["num_dna_isolates"]
    num_stock_isolates = params["num_stock_isolates"]

    num_samples = num_farms * samples_per_farm

    # Volumes per unit (from SOP)
    nb_pre_enrich_ml = 10.0
    nb_pure_culture_ml = 5.0
    msa_vol_per_plate_ml = 30.0
    mha_vol_per_plate_ml = 25.0
    bhi_vol_per_isolate_ml = 5.0
    tsb_glu_ul_per_well = 198.0

    saline_ul_per_well = 800.0
    methanol_ul_per_well = 200.0
    cv_ul_per_well = 200.0
    ethanol_ul_per_well = 160.0

    nfw_ul_per_isolate = 200.0
    stock_broth_ul = 1200.0
    stock_glycerine_ul = 300.0

    # Nutrient Broth
    nb_pre_enrich_total = num_samples * nb_pre_enrich_ml
    nb_pure_total = num_ast_isolates * nb_pure_culture_ml
    nb_vol_ml = (nb_pre_enrich_total + nb_pure_total) * safety_factor
    nb_powder_g = calc_powder(13.0, nb_vol_ml)

    # MSA
    num_msa_plates = num_samples
    msa_vol_ml = num_msa_plates * msa_vol_per_plate_ml * safety_factor
    msa_powder_g = calc_powder(111.0, msa_vol_ml)

    # MHA
    num_mha_plates = num_ast_isolates
    mha_vol_ml = num_mha_plates * mha_vol_per_plate_ml * safety_factor
    mha_powder_g = calc_powder(38.0, mha_vol_ml)

    # BHI
    bhi_vol_ml = num_biofilm_isolates * bhi_vol_per_isolate_ml * safety_factor
    bhi_powder_g = calc_powder(37.0, bhi_vol_ml)

    # TSB + glucose
    total_wells = num_biofilm_isolates * biofilm_replicates
    tsb_glu_ul = total_wells * tsb_glu_ul_per_well * safety_factor
    tsb_glu_ml = tsb_glu_ul / 1000.0
    tsb_powder_g = calc_powder(30.0, tsb_glu_ml)
    glucose_g = 10.0 * (tsb_glu_ml / 1000.0)

    # Biofilm reagents
    saline_ml = total_wells * saline_ul_per_well / 1000.0 * safety_factor
    methanol_ml = total_wells * methanol_ul_per_well / 1000.0 * safety_factor
    cv_ml = total_wells * cv_ul_per_well / 1000.0 * safety_factor
    ethanol_ml = total_wells * ethanol_ul_per_well / 1000.0 * safety_factor

    # DNA extraction
    nfw_ml = num_dna_isolates * nfw_ul_per_isolate / 1000.0 * safety_factor

    # Glycerol stocks
    stock_broth_ml = num_stock_isolates * stock_broth_ul / 1000.0 * safety_factor
    stock_glycerine_ml = num_stock_isolates * stock_glycerine_ul / 1000.0 * safety_factor

    results = {
        "General": {
            "Number of farms": num_farms,
            "Samples per farm": samples_per_farm,
            "Total samples collected": num_samples,
            "Safety factor (%)": f"{safety_factor*100:.0f}",
        },
        "Plates": {
            "MSA plates (1 per sample)": num_msa_plates,
            "MHA plates (AST, 1 per isolate)": num_mha_plates,
            "Total Petri dishes": num_msa_plates + num_mha_plates,
        },
        "Nutrient Broth (NB)": {
            "Total volume (ml)": round(nb_vol_ml, 2),
            "Powder (g)": round(nb_powder_g, 2),
        },
        "Mannitol Salt Agar (MSA)": {
            "Total volume (ml)": round(msa_vol_ml, 2),
            "Powder (g)": round(msa_powder_g, 2),
        },
        "Mueller-Hinton Agar (MHA)": {
            "Total volume (ml)": round(mha_vol_ml, 2),
            "Powder (g)": round(mha_powder_g, 2),
        },
        "Brain Heart Infusion (BHI)": {
            "Total volume (ml)": round(bhi_vol_ml, 2),
            "Powder (g)": round(bhi_powder_g, 2),
        },
        "TSB + 1% Glucose (biofilm)": {
            "Total volume (ml)": round(tsb_glu_ml, 2),
            "TSB powder (g)": round(tsb_powder_g, 2),
            "Glucose powder (g)": round(glucose_g, 2),
        },
        "Biofilm Assay Reagents": {
            "Sterile saline (ml)": round(saline_ml, 2),
            "99% Methanol (ml)": round(methanol_ml, 2),
            "2% Crystal Violet (ml)": round(cv_ml, 2),
            "70% Ethanol (ml)": round(ethanol_ml, 2),
        },
        "DNA Extraction": {
            "Nuclease‑Free Water (ml)": round(nfw_ml, 2),
        },
        "Glycerol Stocks": {
            "Nutrient broth for stocks (ml)": round(stock_broth_ml, 2),
            "Sterile glycerine (ml)": round(stock_glycerine_ml, 2),
        }
    }
    return results

def nas_sop_tab():
    st.markdown("### Molecular and Phenotypic Insights into Antimicrobial Resistant and Biofilm Forming Non‑Aureus Staphylococci")
    st.markdown("**Enter your experimental parameters below.** All calculations follow the SOP document.")

    col1, col2 = st.columns(2)
    with col1:
        num_farms = st.number_input("Number of farms", min_value=1, value=8, step=1, key="nas_farms")
        samples_per_farm = st.number_input("Samples per farm (bulk milk, hand swab, environmental)", min_value=1, value=3, step=1, key="nas_samples_per_farm")
        safety_factor = st.number_input("Safety factor (e.g. 1.1 = 10% extra)", min_value=1.0, value=1.1, step=0.05, format="%.2f", key="nas_safety")
        num_ast_isolates = st.number_input("Number of isolates for AST", min_value=1, value=num_farms*samples_per_farm, step=1, key="nas_ast")

    with col2:
        num_biofilm_isolates = st.number_input("Number of isolates for biofilm assay", min_value=1, value=num_ast_isolates, step=1, key="nas_biofilm")
        biofilm_replicates = st.number_input("Technical replicates per isolate", min_value=1, value=6, step=1, key="nas_replicates")
        num_dna_isolates = st.number_input("Number of isolates for DNA extraction", min_value=1, value=num_biofilm_isolates, step=1, key="nas_dna")
        num_stock_isolates = st.number_input("Number of isolates for glycerol stock", min_value=1, value=num_ast_isolates, step=1, key="nas_stock")

    params = {
        "num_farms": num_farms,
        "samples_per_farm": samples_per_farm,
        "safety_factor": safety_factor,
        "num_ast_isolates": num_ast_isolates,
        "num_biofilm_isolates": num_biofilm_isolates,
        "biofilm_replicates": biofilm_replicates,
        "num_dna_isolates": num_dna_isolates,
        "num_stock_isolates": num_stock_isolates,
    }

    results = run_nas_calculations(params)

    st.markdown("---")
    for category, items in results.items():
        st.markdown(f"**{category}**")
        df = pd.DataFrame(list(items.items()), columns=["Item", "Value"])
        st.dataframe(df, use_container_width=True, hide_index=True)
        st.markdown("---")

    # Export option
    flat_data = []
    for category, items in results.items():
        for key, val in items.items():
            flat_data.append({"Category": category, "Parameter": key, "Value": val})
    export_df = pd.DataFrame(flat_data)
    csv = export_df.to_csv(index=False).encode("utf-8")
    st.download_button("📥 Download NAS results as CSV", data=csv, file_name="nas_sop_results.csv", mime="text/csv")

    with st.expander("📝 Preparation Notes (from SOP)"):
        st.markdown("""
        - **Nutrient Broth**: Dissolve calculated powder in distilled water, autoclave 121°C/15 min.
        - **MSA / MHA / BHI**: Prepare as per standard instructions. Pour plates at ~45‑50°C.
        - **TSB + 1% glucose**:
            1. Prepare base TSB (95% of final volume) and autoclave.
            2. Prepare 20% glucose stock (1 g glucose in 5 ml water, filter‑sterilize).
            3. Add 5 ml of 20% glucose to 95 ml TSB to obtain 1% final.
        - **Biofilm assay**:
            - 6 replicates per isolate in flat‑bottom 96‑well plate.
            - Wash with sterile saline (4×200 µL), fix with 99% methanol (200 µL), stain with 2% crystal violet (200 µL), solubilize with 70% ethanol (160 µL).
            - Read OD at 570 nm.
        - **DNA extraction (boiling method)**:
            - 200 µL nuclease‑free water per isolate, boil 15 min → freeze → boil 10 min → centrifuge.
        - **Glycerol stocks**:
            - Mix 1200 µL overnight broth + 300 µL sterile glycerine (final 20% glycerine). Store at -27°C.
        """)

# ============================================================
# PART 2: PCR Master Mix Calculator
# ============================================================

def calculate_takara(reactions):
    return {
        "Buffer (10X)": 2.5 * reactions,
        "dNTPs (2.5 mM each)": 2.0 * reactions,
        "Forward primer (10 µM)": 0.4 * reactions,
        "Reverse primer (10 µM)": 0.4 * reactions,
        "rTaq enzyme": 0.2 * reactions,
        "Nuclease‑free water": 17.5 * reactions,
        "--- Master mix total": 23.0 * reactions,
        "DNA template (2 µl / reaction)": 2.0 * reactions,
        "Final volume (master mix + DNA)": 25.0 * reactions,
    }

def calculate_kod(reactions):
    return {
        "KOD buffer (10X)": 2.5 * reactions,
        "dNTPs (2 mM each)": 2.5 * reactions,
        "MgCl₂ (25 mM)": 1.5 * reactions,
        "Forward primer (10 µM)": 0.5 * reactions,
        "Reverse primer (10 µM)": 0.5 * reactions,
        "KOD enzyme": 0.5 * reactions,
        "Nuclease‑free water": 16.0 * reactions,
        "--- Master mix total": 24.0 * reactions,
        "DNA template (1 µl / reaction)": 1.0 * reactions,
        "Final volume (master mix + DNA)": 25.0 * reactions,
    }

def calculate_vazyme(reactions):
    return {
        "Vazyme 2X master mix": 12.5 * reactions,
        "Forward primer (10 µM)": 1.0 * reactions,
        "Reverse primer (10 µM)": 1.0 * reactions,
        "Nuclease‑free water": 9.5 * reactions,
        "--- Master mix total": 24.0 * reactions,
        "DNA template (1 µl / reaction)": 1.0 * reactions,
        "Final volume (master mix + DNA)": 25.0 * reactions,
    }

def pcr_tab():
    st.markdown("#### Based on SOP: Takara rTaq, KOD, Vazyme (25 µl total reaction)")

    with st.form("pcr_form"):
        col1, col2 = st.columns(2)
        with col1:
            samples = st.number_input("Number of samples (reactions)", min_value=1, value=24, step=1, key="pcr_samples")
        with col2:
            extra = st.number_input("Extra reactions (pipetting safety)", min_value=0, value=1, step=1, key="pcr_extra")
        enzyme = st.selectbox("Enzyme system", ["Takara rTaq", "KOD", "Vazyme"], key="pcr_enzyme")
        submitted = st.form_submit_button("Calculate Master Mix")

    if submitted:
        total_reactions = samples + extra
        if enzyme == "Takara rTaq":
            volumes = calculate_takara(total_reactions)
        elif enzyme == "KOD":
            volumes = calculate_kod(total_reactions)
        else:
            volumes = calculate_vazyme(total_reactions)

        st.success(f"**Total reactions to prepare:** {total_reactions} (samples {samples} + extra {extra})")
        st.subheader("📋 Reagent Requirements")
        df = pd.DataFrame(list(volumes.items()), columns=["Reagent", "Volume (µl)"])
        df["Volume (µl)"] = df["Volume (µl)"].apply(lambda x: int(x) if x == int(x) else round(x, 1))
        st.dataframe(df, use_container_width=True, hide_index=True)

        with st.expander("Show as plain text"):
            st.code("\n".join([f"{reagent:<35} {volumes[reagent]:>8.1f} µl" for reagent in volumes]))

        st.caption("Note: Always prepare master mix for **total reactions (samples + extra)** to avoid shortage due to pipetting errors.")

# ============================================================
# MAIN APP
# ============================================================

st.set_page_config(page_title="Combined SOP Calculator", layout="wide")
st.title("🧬 Combined Laboratory SOP Calculator")

tab1, tab2 = st.tabs(["🔬 NAS SOP Calculator", "🧪 PCR Master Mix Calculator"])

with tab1:
    nas_sop_tab()

with tab2:
    pcr_tab()