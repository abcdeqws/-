$ErrorActionPreference = "Stop"
$ProjectRoot = Split-Path -Parent $PSScriptRoot
$MysqlBin = "C:\Program Files\MySQL\MySQL Server 8.0\bin"
$BaseDir = "C:\Users\86135\datacenter-mysql"
$DataDir = "$BaseDir\data"
$Config = "$BaseDir\my.cnf"
$InitSql = "$BaseDir\init-users.sql"
$Password = "123"

function Stop-Port3307 {
    Get-NetTCPConnection -LocalPort 3307 -ErrorAction SilentlyContinue | ForEach-Object {
        Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue
    }
    Start-Sleep -Seconds 2
}

function Test-MysqlConn {
    python -c "import pymysql; c=pymysql.connect(host='127.0.0.1',port=3307,user='root',password='$Password'); c.close(); print('ok')"
}

Write-Host "==> 停止旧 MySQL 3307 进程..." -ForegroundColor Cyan
Stop-Port3307

Write-Host "==> 重建 MySQL 数据目录..." -ForegroundColor Cyan
if (Test-Path $DataDir) { Remove-Item $DataDir -Recurse -Force }
New-Item -ItemType Directory -Path $DataDir -Force | Out-Null
& (Join-Path $MysqlBin "mysqld.exe") --defaults-file="$Config" --initialize-insecure
Start-Sleep -Seconds 4

Write-Host "==> 首次启动并初始化用户..." -ForegroundColor Cyan
$p = Start-Process -FilePath (Join-Path $MysqlBin "mysqld.exe") -ArgumentList @(
    "--defaults-file=$Config",
    "--init-file=$InitSql",
    "--console"
) -PassThru -WindowStyle Hidden

$ready = $false
for ($i = 0; $i -lt 30; $i++) {
    Start-Sleep -Seconds 1
    try {
        if ((Test-MysqlConn) -match 'ok') { $ready = $true; break }
    } catch {}
}
if (-not $ready) {
    Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
    throw "MySQL 3307 启动失败"
}

Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

Write-Host "==> 正常启动 MySQL 3307..." -ForegroundColor Cyan
Start-Process -FilePath (Join-Path $MysqlBin "mysqld.exe") -ArgumentList "--defaults-file=$Config" -WindowStyle Hidden
Start-Sleep -Seconds 6
Test-MysqlConn | Out-Null

Write-Host "==> 导入 dat 数据..." -ForegroundColor Cyan
Set-Location (Join-Path $ProjectRoot "backend")
$env:MYSQL_HOST = "127.0.0.1"
$env:MYSQL_PORT = "3307"
$env:MYSQL_PASSWORD = $Password
$env:MYSQL_CNF = $Config
python import_data.py
if ($LASTEXITCODE -ne 0) { throw "数据导入失败" }

Write-Host "==> 启动后端 API..." -ForegroundColor Cyan
Start-Process python -ArgumentList "app.py" -WorkingDirectory (Join-Path $ProjectRoot "backend") -WindowStyle Hidden
Start-Sleep -Seconds 3

Write-Host "==> 启动前端大屏..." -ForegroundColor Cyan
Start-Process npm -ArgumentList "run","dev" -WorkingDirectory $ProjectRoot -WindowStyle Hidden
Start-Sleep -Seconds 5

$health = Invoke-RestMethod "http://127.0.0.1:5000/api/health" -TimeoutSec 10
Write-Host ""
Write-Host "全部完成!" -ForegroundColor Green
Write-Host "  MySQL: 127.0.0.1:3307  密码: $Password" -ForegroundColor Green
Write-Host "  数据源: $($health.source)  数据库: $($health.database)" -ForegroundColor Green
Write-Host "  大屏: http://localhost:5173" -ForegroundColor Green
