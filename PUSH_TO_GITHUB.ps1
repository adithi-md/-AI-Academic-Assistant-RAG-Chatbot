# AI Academic Assistant - GitHub Push Script
# This script will push your project to GitHub automatically

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  AI ACADEMIC ASSISTANT - GITHUB PUSH  " -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Repository URL
$repoUrl = "https://github.com/adithi-md/-AI-Academic-Assistant-RAG-Chatbot.git"

Write-Host "Repository: $repoUrl" -ForegroundColor Yellow
Write-Host ""

# Step 1: Clean old Git history
Write-Host "[1/5] Cleaning old Git history..." -ForegroundColor Green
if (Test-Path ".git") {
    Remove-Item -Recurse -Force .git
    Write-Host "   ✓ Old Git history removed" -ForegroundColor Gray
} else {
    Write-Host "   ✓ No old Git history found" -ForegroundColor Gray
}

# Step 2: Initialize new repository
Write-Host "[2/5] Initializing new Git repository..." -ForegroundColor Green
git init
git branch -M main
Write-Host "   ✓ Repository initialized on 'main' branch" -ForegroundColor Gray

# Step 3: Add remote
Write-Host "[3/5] Adding remote repository..." -ForegroundColor Green
git remote add origin $repoUrl
Write-Host "   ✓ Remote 'origin' added" -ForegroundColor Gray

# Step 4: Stage and commit
Write-Host "[4/5] Staging files and creating commit..." -ForegroundColor Green
git add .
Write-Host "   ✓ Files staged" -ForegroundColor Gray

$commitMessage = @"
Initial commit: AI Academic Assistant RAG Chatbot

- Complete Flask backend with RAG pipeline
- ChatGPT-style frontend interface  
- LangChain + ChromaDB + Ollama integration
- Conversation management system
- Ultra-fast phi3 model optimization
- Response caching and fallback modes
- Professional documentation
- Production-ready code
"@

git commit -m $commitMessage
Write-Host "   ✓ Commit created" -ForegroundColor Gray

# Step 5: Push to GitHub
Write-Host "[5/5] Pushing to GitHub..." -ForegroundColor Green
Write-Host ""
Write-Host "   Pushing to: $repoUrl" -ForegroundColor Yellow
Write-Host "   This may take a moment..." -ForegroundColor Yellow
Write-Host ""

git push -u origin main --force

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "  ✓ SUCCESS! Project pushed to GitHub  " -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "View your repository at:" -ForegroundColor Cyan
    Write-Host $repoUrl.Replace(".git", "") -ForegroundColor White
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "1. Visit your GitHub repository" -ForegroundColor Gray
    Write-Host "2. Add repository description and topics" -ForegroundColor Gray
    Write-Host "3. Verify README displays correctly" -ForegroundColor Gray
    Write-Host "4. Share with professors/evaluators" -ForegroundColor Gray
    Write-Host ""
} else {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "  ✗ PUSH FAILED - See errors above     " -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Common solutions:" -ForegroundColor Yellow
    Write-Host "1. Check your internet connection" -ForegroundColor Gray
    Write-Host "2. Verify GitHub credentials" -ForegroundColor Gray
    Write-Host "3. Check repository URL is correct" -ForegroundColor Gray
    Write-Host "4. See GITHUB_PUSH_GUIDE.md for troubleshooting" -ForegroundColor Gray
    Write-Host ""
}

Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
