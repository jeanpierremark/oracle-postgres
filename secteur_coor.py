import pandas as pd

# Load file
file_path = "agence.csv"
df = pd.read_csv(file_path)

# Function to add "Secteur" prefix if not already specified
def format_nom(nom):
    if isinstance(nom, str):
        if nom.lower().startswith(("secteur", "centre")):
            return nom
        else:
            return f"Secteur {nom}"
    return nom

# Apply transformation
df["nom"] = df["nom"].apply(format_nom)

# Save updated file
output_path = "agence_secteurs.csv"
df.to_csv(output_path, index=False)

output_path
