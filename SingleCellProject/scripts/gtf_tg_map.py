import re
import sys
from pathlib import Path

def extract_attribute(attribute_string, key):
    """Find the definied pattern in the string."""

    match = re.search(r'{}\s+"([^"]+)"'.format(key), attribute_string)
    return match.group(1) if match else None


def main():

    gtf_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    visited = set()
    with open(gtf_path, "r") as gtf, open(output_path, "w") as out:
        for line in gtf:

            # Skip header values
            if line.startswith("#"):
                continue

            columns = line.split("\t")
            
            if columns[2] == "transcript":
                
                values = columns[8]
                
                transcript_id = extract_attribute(values, "transcript_id")
                transcript_version = extract_attribute(values, "transcript_version")
                gene_id = extract_attribute(values, "gene_id")

                # Make each transcript unique, 
                transcript = f"{transcript_id}.{transcript_version}" if transcript_version else transcript_id

                if transcript not in visited:
                    # one transcript must map to one gene!
                    visited.add(transcript)
                    out.write(f"{transcript}\t{gene_id}\n")

if __name__ == "__main__":
    main()
    

    