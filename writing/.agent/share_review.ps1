# Prints the public link of the manuscript review page.
# Reuses the running Cloudflare tunnel if it still answers, otherwise starts the server and/or a new tunnel.
$page = 'manuscript2_journal.html'
$urlFile = Join-Path $env:TEMP 'paper2_tunnel_url.txt'
$log = Join-Path $env:TEMP 'paper2_tunnel.log'
$cf = 'C:\Program Files (x86)\cloudflared\cloudflared.exe'

function Up($u) {
    try { (Invoke-WebRequest "$u/$page" -Method Head -UseBasicParsing -TimeoutSec 5).StatusCode -eq 200 } catch { $false }
}

function Spawn($cmd) {
    # Launch detached via WMI so child processes never inherit stdout/stderr pipes and never block the caller.
    $cfg = New-CimInstance -ClassName Win32_ProcessStartup -Property @{ ShowWindow = [uint16]0 } -ClientOnly
    $r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; ProcessStartupInformation = $cfg }
    if ($r.ReturnValue -ne 0) { throw "Failed to start: $cmd (code $($r.ReturnValue))" }
}

if (-not (Up 'http://127.0.0.1:8766')) {
    $py = (Get-Command python -ErrorAction Stop).Source
    Spawn "`"$py`" `"$PSScriptRoot\review_server.py`""
    for ($i = 0; $i -lt 10 -and -not (Up 'http://127.0.0.1:8766'); $i++) { Start-Sleep 1 }
}

$url = if (Test-Path $urlFile) { (Get-Content $urlFile -Raw).Trim() }
if (-not ($url -and (Up $url))) {
    Remove-Item $log -ErrorAction SilentlyContinue
    Spawn "`"$cf`" tunnel --logfile `"$log`" --url http://127.0.0.1:8766"
    $url = $null
    for ($i = 0; $i -lt 30 -and -not $url; $i++) {
        Start-Sleep 1
        $m = Select-String -Path $log -Pattern 'https://[a-z0-9-]+\.trycloudflare\.com' -ErrorAction SilentlyContinue | Select-Object -First 1
        if ($m) { $url = $m.Matches.Value }
    }
    if (-not $url) { throw "Timed out waiting for cloudflared tunnel URL. See $log" }
    for ($i = 0; $i -lt 20 -and -not (Up $url); $i++) { Start-Sleep 1 }
    Set-Content $urlFile $url
}
"$url/$page"
