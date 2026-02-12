#!/bin/bash

# AppGoldMiner Management Script

echo "--- 1. Checking Dependencies ---"
pip install -r requirements.txt

echo ""
echo "--- 2. Running Test Suite ---"
python -m pytest

if [ $? -eq 0 ]; then
    echo "✅ Tests Passed!"
else
    echo "❌ Tests Failed! Please check the output above."
    exit 1
fi

echo ""
echo "--- 3. Starting Flask Server ---"
echo "App will be available at http://localhost:5000"
echo "Press Ctrl+C to stop."
python run.py
