# 如意数据大屏 - GitHub 上传脚本
# 用法：在项目根目录 PowerShell 中执行 .\scripts\upload-github.ps1

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot\..

Write-Host ">>> 检查 GitHub 登录状态..." -ForegroundColor Cyan
gh auth status
if ($LASTEXITCODE -ne 0) {
    Write-Host ">>> 请先完成 GitHub 登录（会打开浏览器）..." -ForegroundColor Yellow
    gh auth login --hostname github.com --git-protocol https --web
}

Write-Host ">>> 创建 GitHub 仓库并推送..." -ForegroundColor Cyan
gh repo create RuyiBigScreen --public --source=. --remote=origin --description "如意数据大屏 - 教学型数据可视化大屏开源项目" --push

Write-Host ">>> 完成！仓库地址：" -ForegroundColor Green
gh repo view --web 2>$null
gh repo view --json url -q ".url"
