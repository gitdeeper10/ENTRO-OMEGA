#!/bin/bash
# ENTRO-OMEGA - Run Validation Experiments

echo "=========================================="
echo "ENTRO-OMEGA (E-LAB-10) - Validation"
echo "=========================================="

# تشغيل التحقق على جميع البيئات
python bin/validate.py

echo ""
echo "✅ Validation complete"
