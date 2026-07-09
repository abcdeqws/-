$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$MysqlBin = "C:\Program Files\MySQL\MySQL Server 8.0\bin"
$BaseDir = "C:\Users\86135\datacenter-mysql"
$DataDir = "$BaseDir\data"
$Config = "$BaseDir\my.cnf"
$Password = "123"

New-Item -ItemType Directory -Path $DataDir -Force | Out-Null

if (-not (Test-Path "$DataDir\mysql")) {
    Write-Host "[1/4] 初始化 MySQL 数据目录..." -ForegroundColor Cyan
    & (Join-Path $MysqlBin "mysqld.exe") --defaults-file="$Config" --initialize-insecure
    Start-Sleep -Seconds 3
}

$portInUse = Get-NetTCPConnection -LocalPort 3307 -State Listen -ErrorAction SilentlyContinue
if (-not $portInUse) {
    Write-Host "[2/4] 启动 MySQL (3307)..." -ForegroundColor Cyan
    Start-Process -FilePath (Join-Path $MysqlBin "mysqld.exe") -ArgumentList "--defaults-file=$Config" -WindowStyle Hidden
    Start-Sleep -Seconds 8
}

Write-Host "[3/4] 设置 root 密码..." -ForegroundColor Cyan
& (Join-Path $MysqlBin "mysql.exe") --defaults-file="$Config" -u root -e "ALTER USER 'root'@'localhost' IDENTIFIED BY '$Password'; FLUSH PRIVILEGES;"

Write-Host "[4/4] 导入 dat 数据..." -ForegroundColor Cyan
Set-Location (Join-Path $ProjectRoot "backend")
python import_data.py
if ($LASTEXITCODE -ne 0) { throw "数据导入失败" }

Write-Host "完成! MySQL 3307 + 数据导入成功" -ForegroundColor Green
