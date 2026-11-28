import json
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
import torch
from torch import nn
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "experiment_config.json"
MODEL_PATH = BASE_DIR / "models" / "wgan_gp_generator.pth"
DATA_PATH = BASE_DIR / "bank-full.csv"

st.set_page_config(page_title="Synthetic Bank Marketing Data Generator", page_icon="📊", layout="wide")

class Generator(nn.Module):
    """Generator architecture used in the Phase 3 WGAN-GP experiment."""
    def __init__(self, noise_dim: int, data_dim: int):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(noise_dim, 256), nn.ReLU(),
            nn.Linear(256, 512), nn.ReLU(),
            nn.Linear(512, 256), nn.ReLU(),
            nn.Linear(256, data_dim), nn.Sigmoid()
        )

    def forward(self, z):
        return self.net(z)

@st.cache_resource
def load_assets():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        config = json.load(f)

    numeric_cols = config["numeric_columns"]
    categorical_cols = config["categorical_columns"]
    feature_columns = config["feature_columns"]

    # Recreate the exact Phase 3 training split and scaler for inverse transformation.
    raw = pd.read_csv(DATA_PATH, sep=";")
    selected = raw[numeric_cols + categorical_cols].copy()
    train_raw, _ = train_test_split(
        selected, test_size=0.20, random_state=config["seed"],
        stratify=selected["y"]
    )
    scaler = MinMaxScaler()
    scaler.fit(train_raw[numeric_cols])

    model = Generator(config["noise_dim"], config["data_dim"])
    state = torch.load(MODEL_PATH, map_location="cpu", weights_only=True)
    model.load_state_dict(state)
    model.eval()
    return config, scaler, model

def decode_records(generated, config, scaler):
    columns = config["feature_columns"]
    numeric_cols = config["numeric_columns"]
    categorical_cols = config["categorical_columns"]
    encoded = pd.DataFrame(generated, columns=columns)

    output = pd.DataFrame(index=encoded.index)

    # Inverse-transform numerical features back to their original units.
    numeric_values = scaler.inverse_transform(encoded[numeric_cols])
    numeric_df = pd.DataFrame(numeric_values, columns=numeric_cols)
    for col in numeric_cols:
        output[col] = numeric_df[col].round(2)

    # Convert each generated one-hot group to its highest-scoring category.
    for category in categorical_cols:
        group_cols = [c for c in columns if c.startswith(category + "_")]
        if not group_cols:
            continue
        values = encoded[group_cols].to_numpy()
        winner_idx = values.argmax(axis=1)
        labels = [group_cols[i][len(category) + 1:] for i in winner_idx]
        output[category] = labels

    ordered = numeric_cols + [c for c in categorical_cols if c in output.columns]
    return output[ordered]

st.title("Synthetic Bank Marketing Data Generator")
st.caption("WGAN-GP | Synthetic Tabular Data Generation | UCI Bank Marketing Dataset")
st.write(
    "Generate synthetic customer and campaign records using the trained WGAN-GP model. These records are artificially generated and should not be interpreted as real customer data or assumed to be privacy-safe."
)

try:
    config, scaler, generator = load_assets()
except Exception as exc:
    st.error("The model or its supporting files could not be loaded.")
    st.exception(exc)
    st.stop()

with st.sidebar:
    st.header("Generation settings")
    record_count = st.slider("Number of synthetic records", min_value=10, max_value=2000, value=100, step=10)
    seed = st.number_input("Random seed", min_value=0, max_value=999999, value=42, step=1)
    generate = st.button("Generate synthetic data", type="primary", use_container_width=True)
    st.divider()
    st.caption("Model: WGAN-GP Generator")
    st.caption(f"Input noise dimension: {config['noise_dim']}")
    st.caption(f"Output feature dimension: {config['data_dim']}")

col1, col2, col3 = st.columns(3)
col1.metric("Model", "WGAN-GP")
col2.metric("Training epochs", str(config["wgan_epochs"]))
col3.metric("Training records used", "36,168")

if "synthetic_df" not in st.session_state:
    st.session_state.synthetic_df = None

if generate:
    torch.manual_seed(int(seed))
    np.random.seed(int(seed))
    with torch.no_grad():
        noise = torch.randn(int(record_count), config["noise_dim"])
        generated = generator(noise).cpu().numpy()
    st.session_state.synthetic_df = decode_records(generated, config, scaler)
    st.session_state.generated_seed = int(seed)

if st.session_state.synthetic_df is None:
    st.info("Choose the number of records and click **Generate synthetic data** in the sidebar.")
    st.subheader("How It Works")
    st.markdown(
        "- Loads the trained WGAN-GP generator.\n"
        "- Transforms generated numerical values back to the dataset's original scale.\n"
        "- Converts categorical outputs into their highest-scoring categories.\n"
        "- Displays a preview of the generated records.\n"
        "- Provides an option to download the synthetic dataset as a CSV file."
    )
else:
    synthetic_df = st.session_state.synthetic_df
    st.success(f"Generated {len(synthetic_df):,} synthetic records (seed: {st.session_state.generated_seed}).")
    st.subheader("Generated data preview")
    st.dataframe(synthetic_df.head(25), use_container_width=True)

    csv_bytes = synthetic_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download synthetic records (CSV)",
        data=csv_bytes,
        file_name="wgan_gp_synthetic_bank_marketing.csv",
        mime="text/csv",
        type="primary"
    )

    st.subheader("Generated data summary")
    left, right = st.columns(2)
    with left:
        st.write("Numerical feature summary")
        st.dataframe(synthetic_df[config["numeric_columns"]].describe().T, use_container_width=True)
    with right:
        st.write("Generated target distribution")
        target_counts = synthetic_df["y"].value_counts().rename_axis("Subscription").reset_index(name="Records")
        st.bar_chart(target_counts.set_index("Subscription"))

    selected_numeric = st.selectbox("Choose a numerical feature to inspect", config["numeric_columns"])
    st.bar_chart(synthetic_df[selected_numeric].value_counts(bins=20, sort=False))

st.divider()
st.caption(
    "**Note:** This application is an academic prototype. Synthetic data may not fully preserve the statistical properties of the original dataset, and privacy protection is not guaranteed. Generated records should not be treated as real customer information."
)
