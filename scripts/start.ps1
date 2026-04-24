$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location "$scriptDir\.."

docker build -t pm-app .
docker run --rm -d -p 8000:8000 --name pm-app pm-app
Write-Output "Started pm-app on http://localhost:8000"
