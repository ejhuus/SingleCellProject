#!/bin/bash

TRANSCRIPTS="$1"
INDEX="$2"

salmon index --transcripts TRANSCRIPTS --index INDEX
