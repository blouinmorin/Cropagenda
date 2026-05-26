from Bio import Entrez
from Bio import SeqIO

Entrez.email = "your_email@example.com"

SPECIES = "Spodoptera frugiperda"
GENE = "CYP450"

print("\n=== Cropagenda ===")
print(f"Searching for {GENE} in {SPECIES}...\n")

query = f"{SPECIES}[Organism] AND {GENE}[Gene]"

search_handle = Entrez.esearch(
    db="protein",
    term=query,
    retmax=5
)

search_results = Entrez.read(search_handle)

protein_ids = search_results["IdList"]

if not protein_ids:
    print("No proteins found.")
    exit()

protein_id = protein_ids[0]

fetch_handle = Entrez.efetch(
    db="protein",
    id=protein_id,
    rettype="fasta",
    retmode="text"
)

record = SeqIO.read(fetch_handle, "fasta")

print("Protein Found:")
print(record.description)

print("\nSequence Length:")
print(len(record.seq))

print("\nSequence Preview:")
print(str(record.seq)[:300])