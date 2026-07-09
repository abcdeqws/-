$ErrorActionPreference = "Stop"
$MysqlBin = "C:\Program Files\MySQL\MySQL Server 8.0\bin"
$Config = "C:\Users\86135\datacenter-mysql\my.cnf"
$Password = "123"

# 停止 3307 上的 mysqld
Get-NetTCPConnection -LocalPort 3307 -ErrorAction SilentlyContinue | ForEach-Object {
    Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue
}
Start-Sleep -Seconds 2

Write-Host "临时启动 MySQL (skip-grant-tables)..." -ForegroundColor Cyan
$p = Start-Process -FilePath (Join-Path $MysqlBin "mysqld.exe") -ArgumentList @(
    "--defaults-file=$Config",
    "--skip-grant-tables",
    "--skip-networking=0"
) -PassThru -WindowStyle Hidden
Start-Sleep -Seconds 6

$sql = @"
FLUSH PRIVILEGES;
ALTER USER 'root'@'localhost' IDENTIFIED BY '$Password';
CREATE USER IF NOT EXISTS 'root'@'127.0.0.1' IDENTIFIED BY '$Password';
CREATE USER IF NOT EXISTS 'root'@'%' IDENTIFIED BY '$Password';
GRANT ALL PRIVILEGES ON *.* TO 'root'@'localhost' WITH GRANT OPTION;
GRANT ALL PRIVILEGES ON *.* TO 'root'@'127.0.0.1' WITH GRANT OPTION;
GRANT ALL PRIVILEGES ON *.* TO 'root'@'%' WITH GRANT OPTION;
FLUSH PRIVILEGES;
"@

$sqlFile = Join-Path $env:TEMP "fix-mysql-users.sql"
Set-Content -Path $sqlFile -Value $sql -Encoding UTF8

Write-Host "修复用户权限..." -ForegroundColor Cyan
Get-Content $sqlFile -Raw | & (Join-Path $MysqlBin "mysql.exe") -h 127.0.0.1 -P 3307 -u root --force

Stop-Process -Id $p.Id -Force -ErrorAction SilentlyContinue
Start-Sleep -Seconds 2

Write-Host "正常启动 MySQL 3307..." -ForegroundColor Cyan
Start-Process -FilePath (Join-Path $MysqlBin "mysqld.exe") -ArgumentList "--defaults-file=$Config" -WindowStyle Hidden
Start-Sleep -Seconds 6

python -c "import pymysql; c=pymysql.connect(host='127.0.0.1',port=3307,user='root',password='$Password'); print('连接成功'); c.close()"
Write-Host "MySQL 权限修复完成" -ForegroundColor Green
