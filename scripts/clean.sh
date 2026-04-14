#!/bin/bash
# ENTRO-OMEGA - Clean temporary files

echo "Cleaning ENTRO-OMEGA project..."

# حذف ملفات Python المترجمة
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete
find . -type f -name "*.pyo" -delete

# حذف مجلدات البناء
rm -rf build/ dist/ *.egg-info .pytest_cache .coverage htmlcov/

# حذف مجلدات البيئة الافتراضية
rm -rf .venv/ venv/ ENV/

echo "✅ Clean complete"
