#!/bin/bash
# ENTRO-OMEGA - Build and Test Script

echo "=========================================="
echo "ENTRO-OMEGA (E-LAB-10) - Build & Test"
echo "=========================================="

# تنظيف الملفات القديمة
rm -rf dist/ build/ *.egg-info

# تشغيل الاختبارات
echo ""
echo "🧪 Running unit tests..."
python -m pytest tests/ -v

# بناء الحزمة
echo ""
echo "📦 Building package..."
python -m build

# التحقق من الملفات
echo ""
echo "✅ Build complete:"
ls -la dist/

echo ""
echo "=========================================="
echo "Done"
echo "=========================================="
