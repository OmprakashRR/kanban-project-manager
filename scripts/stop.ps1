$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location "$scriptDir\.."

docker stop pm-app | Out-Null
docker rm pm-app | Out-Null
Write-Output "Stopped pm-app"
