import sys

def analyze_fasta(filepath):
    sequences = {}
    current_header = None
    current_seq = []

    with open(filepath, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if current_header:
                    sequences[current_header] = "".join(current_seq).upper()
                current_header = line[1:]
                current_seq = []
            else:
                current_seq.append(line)
        if current_header:
            sequences[current_header] = "".join(current_seq).upper()

    for header, seq in sequences.items():
        length = len(seq)
        a_count = seq.count("A")
        t_count = seq.count("T")
        g_count = seq.count("G")
        c_count = seq.count("C")
        gc_content = ((g_count + c_count) / length * 100) if length > 0 else 0

        print(f"Header: {header}")
        print(f"Length: {length} bp")
        print(f"Composition -> A: {a_count} ({a_count/length*100:.2f}%), "
              f"T: {t_count} ({t_count/length*100:.2f}%), "
              f"G: {g_count} ({g_count/length*100:.2f}%), "
              f"C: {c_count} ({c_count/length*100:.2f}%)")
        print(f"GC Content: {gc_content:.2f}%")
        print("-" * 50)

if __name__ == "__main__":
    fasta_file = sys.argv[1] if len(sys.argv) > 1 else "sequence.fasta.txt"
    analyze_fasta(fasta_file)
