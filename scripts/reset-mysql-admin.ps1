# 以管理员身份运行此脚本，将 MySQL root 密码重置为 123
# 右键 PowerShell -> 以管理员身份运行 -> .\scripts\reset-mysql-admin.ps1

$ErrorActionPreference = "Stop"
$MysqlBin = "C:\Program Files\MySQL\MySQL Server 8.0\bin"
$Password = "123"

Write-Host "停止 MySQL 服务..." -ForegroundColor Cyan
Stop-Service MySQL80 -Force
Start-Sleep -Seconds 3

$initSql = @"
ALTER USER 'root'@'localhost' IDENTIFIED BY '$Password';
FLUSH PRIVILEGES;
"@

$initFile = Join-Path $env:TEMP "mysql-init-reset.sql"
Set-Content -Path $initFile -Value $initSql -Encoding UTF8

Write-Host "重置密码为 $Password ..." -ForegroundColor Cyan
$mysqld = Join-Path $MysqlBin "mysqld.exe"
$p = Start-Process -FilePath $mysqld -ArgumentList @(
    "--defaults-file=C:\ProgramData\MySQL\MySQL Server 8.0\my.ini",
    "--init-file=$initFile",
    "--console"
) -PassThru -WindowStyle Hidden

Start-Sleep -Seconds 10
if (-not $p.HasExited) { Stop-Process -Id $p.Id -Force }
Start-Sleep -Seconds 2

Write-Host "启动 MySQL 服务..." -ForegroundColor Cyan
Start-Service MySQL80
Start-Sleep -Seconds 3
Remove-Item $initFile -Force -ErrorAction SilentlyContinue

& (Join-Path $MysqlBin "mysql.exe") -u root -p$Password -e "SELECT 'MySQL 密码重置成功' AS result;"
Write-Host "完成! root 密码已设为: $Password" -ForegroundColor Green
