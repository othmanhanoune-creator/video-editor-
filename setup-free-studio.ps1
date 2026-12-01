$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
Write-Host 'ChanglongFlor Studio | local free edition'
Write-Host 'First run requires Internet for free packages and models. No paid API key.'
function Refresh-Path {
    $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') + ';' + $env:LOCALAPPDATA + '\Microsoft\WinGet\Links;' + $env:LOCALAPPDATA + '\Programs\Ollama'
}
function Ensure-Command($name,$package) {
    if (Get-Command $name -ErrorAction SilentlyContinue) { return }
    if (!(Get-Command winget -ErrorAction SilentlyContinue)) { throw "Install $package manually, then run this again." }
    $answer = Read-Host "$name is missing. Install free package $package using winget? [Y/N]"
    if ($answer -notmatch '^[Yy]$') { throw "Required dependency: $package" }
    winget install --id $package -e --accept-package-agreements --accept-source-agreements
    if ($LASTEXITCODE -ne 0) { throw "Installer returned $LASTEXITCODE for $package. Install it manually if needed." }
    Refresh-Path
    if (!(Get-Command $name -ErrorAction SilentlyContinue)) { throw "$name installed. Close this window and run again." }
}
Ensure-Command py 'Python.Python.3.11'
& py -3.11 -c "import sys; assert sys.version_info[:2] == (3,11)"
if ($LASTEXITCODE -ne 0) { throw 'Install Python 3.11 from python.org (including the py launcher).' }
Ensure-Command ffmpeg 'Gyan.FFmpeg'
Ensure-Command ffprobe 'Gyan.FFmpeg'
Ensure-Command ollama 'Ollama.Ollama'
$env:CHANG_LONG_FREE_ONLY = '1'
$env:PEAKCUT_HOST = '127.0.0.1'
$env:PEAKCUT_PORT = '8765'
$env:PEAKCUT_PUBLIC_URL = 'http://127.0.0.1:8765'
$env:PEAKCUT_ACCOUNTS = '0'
$env:PEAKCUT_DATA = Join-Path $PSScriptRoot 'data-free'
$env:PEAKCUT_AI_PROVIDER = 'ollama'
$env:PEAKCUT_AI_MODELS = 'qwen2.5:7b'
$env:PEAKCUT_AI_BASE_URL = 'http://127.0.0.1:11434/v1'
$env:PEAKCUT_AI_KEY = ''
$env:PEAKCUT_ASR_URL = ''
$env:PEAKCUT_ASR_TOKEN = ''
$env:NO_PROXY = 'localhost,127.0.0.1,::1'
$env:PEAKCUT_RELEASE_NOTICE = '0'
$env:PEAKCUT_REPO_URL = ''
$env:PEAKCUT_FOLLOW_URL = ''
$env:PEAKCUT_LISTEN = '0'
$env:PEAKCUT_YT_TRANSCRIPT = '0'
$env:DATABASE_URL = 'sqlite:///' + ($env:PEAKCUT_DATA.Replace('\','/')) + '/studio.db'
if (!(Test-Path '.venv\Scripts\python.exe')) {
    & py -3.11 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Virtual environment creation failed.' }
}
$python = Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
$hash = (Get-FileHash requirements.txt -Algorithm SHA256).Hash
$marker = '.venv\requirements.sha256'
if (!(Test-Path $marker) -or ((Get-Content $marker -Raw).Trim() -ne $hash)) {
    & $python -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed. Check Internet access and the pip error above.' }
    Set-Content $marker $hash
}
try { Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 4 | Out-Null } catch {
    Start-Process -FilePath (Get-Command ollama).Source -ArgumentList 'serve' -WindowStyle Minimized
    $ready = $false
    for ($i=0; $i -lt 30; $i++) {
        Start-Sleep -Seconds 1
        try { Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 2 | Out-Null; $ready=$true; break } catch {}
    }
    if (!$ready) { throw 'Ollama did not start. Open Ollama manually and run this again.' }
}
$tags = Invoke-RestMethod 'http://127.0.0.1:11434/api/tags'
if (!($tags.models | Where-Object { $_.name -eq $env:PEAKCUT_AI_MODELS })) {
    Write-Host 'Downloading Qwen2.5 7B (several GB, free local model).'
    & ollama pull $env:PEAKCUT_AI_MODELS
    if ($LASTEXITCODE -ne 0) { throw 'Model download failed. Try again when Internet is available.' }
}
Write-Host 'Checking speech model (one-time download if missing).'
& $python -m studio.fetch_model en
if ($LASTEXITCODE -ne 0) { throw 'Speech model unavailable. Check connection or install the existing model archive into data-free\models.' }
& $python -m compileall -q studio
if ($LASTEXITCODE -ne 0) { throw 'Python syntax check failed.' }
& $python smoke-free-studio.py
if ($LASTEXITCODE -ne 0) { throw 'Local smoke test failed. See the diagnostics above.' }
Write-Host 'Starting studio at http://127.0.0.1:8765/app'
Write-Host 'Close this terminal to stop the studio. Open the URL in your browser.'
Start-Process powershell -WindowStyle Hidden -ArgumentList '-NoProfile','-Command',"for (`$i=0; `$i -lt 30; `$i++){try{Invoke-RestMethod http://127.0.0.1:8765/healthz -TimeoutSec 2 | Out-Null; Start-Process http://127.0.0.1:8765/app; break}catch{Start-Sleep -Seconds 2}}"
& $python -m studio.server
if ($LASTEXITCODE -ne 0) { throw 'Studio stopped with an error.' }
