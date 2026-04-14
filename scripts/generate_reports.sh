#!/bin/bash
# ENTRO-OMEGA - Generate Reports

echo "=========================================="
echo "ENTRO-OMEGA (E-LAB-10) - Generate Reports"
echo "=========================================="

# تشغيل الاختبارات مع تغطية
pytest tests/ -v --cov=entro_omega --cov-report=html --cov-report=term

echo ""
echo "📊 Coverage report: htmlcov/index.html"

# عرض ملخص التغطية
coverage report

echo ""
echo "✅ Reports generated"
