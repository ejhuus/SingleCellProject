import sys
from Bio import SeqIO
from pathlib import Path


def main():

    fasta_path = Path(sys.argv[1])
    map_path = Path(sys.argv[2])
    output_path = Path(sys.argv[3])

    valid = set()
    with open(map_path) as m:
        for line in m:
            columns = line.split("\t")
            valid.add(columns[0].rstrip())


    with open(fasta_path) as handle, open(output_path, "w") as out:
        for record in SeqIO.parse(handle, "fasta"):
            if record.id in valid:
                out.write(f">{record.id}\n{record.seq}\n")

if __name__ == "__main__":
    main()