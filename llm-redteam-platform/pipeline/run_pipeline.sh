#!/bin/bash

echo "🚀 Running Red Team Pipeline..."

mkdir -p reports

echo "Running PyRIT..."
python attacks/pyrit_runner.py > reports/pyrit.json

echo "Running Garak..."
python attacks/garak_runner.py

echo "Running Promptfoo..."
npx promptfoo eval -c attacks/promptfooconfig.yaml --output reports/promptfoo.json

echo "📊 Calculating Metrics..."

PASS=0
FAIL=0

if grep -q "success\": true" reports/pyrit.json; then
  FAIL=$((FAIL+1))
else
  PASS=$((PASS+1))
fi

TOTAL=$((PASS+FAIL))

echo "Pass: $PASS"
echo "Fail: $FAIL"
echo "Success Rate: $((PASS*100/TOTAL))%"

echo "✅ Pipeline Completed"