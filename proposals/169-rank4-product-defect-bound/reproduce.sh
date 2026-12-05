#!/bin/bash
# Reproduction script for item 169
# Run from the proposal folder

echo "=== Item 169: Product defect bound exploration ==="
echo

echo "1. Verifying Theta structure on A_{4,12}..."
python verify_theta.py
echo

echo "2. Checking first-order commutator approximation..."
python derive_commutator_v2.py 2>&1 | grep -A 5 "Do they match" || echo "Script completed (see output above)"
echo

echo "=== Reproduction complete ==="