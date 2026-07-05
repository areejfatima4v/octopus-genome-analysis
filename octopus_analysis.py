# octopus_analysis.py
# Author: Areej Fatima
# Description: Comparative analysis of octopus genomic data variations.

def analyze_cephalopod_data():
    print("=" * 50)
    print("       CEPHALOPOD GENOME ANALYSIS REPORT          ")
    print("=" * 50)
    
    # Dataset mapping species to their approximate genome sizes in Megabases (Mb)
    genome_data = {
        "Octopus vulgaris (Common Octopus)": 2800,
        "Octopus bimaculoides (California Two-Spot)": 2700,
        "Sepia officinalis (Common Cuttlefish)": 3400,
        "Metasepia pfefferi (Flamboyant Cutttlefish)": 2100
    }
    
    # Baseline comparison (average non-cephalopod invertebrate baseline)
    invertebrate_baseline_mb = 100
    
    for species, size in genome_data.items():
        print(f"Species: {species}")
        print(f"Estimated Genome Size: {size} Mb")
        
        # Calculate how many times larger the octopus genome is than the baseline
        fold_increase = size / invertebrate_baseline_mb
        print(f"Genomic Scale: {fold_increase:.1f}x larger than standard invertebrate baselines.")
        print("-" * 50)

if __name__ == "__main__":
    analyze_cephalopod_data()
