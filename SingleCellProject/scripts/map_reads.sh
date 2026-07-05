#!/bin/bash

INDEX="$1"
READ1="$2"
READ2="$3"
MAPPER="$4"
OUTPUT="$5"

salmon quant --index "$INDEX" \
	-1 "$READ1" \
	-2 "$READ2" \
	-l A \
	--geneMap "$MAPPER" \
	-o "$OUTPUT"
