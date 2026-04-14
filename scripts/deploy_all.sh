#!/bin/bash
# ENTRO-OMEGA - Deploy to All Platforms

echo "=========================================="
echo "ENTRO-OMEGA (E-LAB-10) - Deploy to All"
echo "=========================================="

# GitHub
echo ""
echo "📤 Pushing to GitHub..."
git push github main

# GitLab
echo ""
echo "📤 Pushing to GitLab..."
git push gitlab main

# Bitbucket
echo ""
echo "📤 Pushing to Bitbucket..."
git push bitbucket main

# Codeberg
echo ""
echo "📤 Pushing to Codeberg..."
git push codeberg main

echo ""
echo "=========================================="
echo "✅ Deployed to all platforms"
echo "=========================================="
