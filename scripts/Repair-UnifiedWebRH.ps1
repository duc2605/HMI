#Requires -RunAsAdministrator
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$appCmd = Join-Path $env:windir 'System32\inetsrv\appcmd.exe'
$configFile = Join-Path $env:windir 'System32\inetsrv\config\applicationHost.config'
$expectedRoot = Join-Path $env:ProgramFiles 'Siemens\Automation\WinCCUnified\WebRH'

function Invoke-AppCmdChecked {
    param([string[]]$CommandArguments)
    $output = & $appCmd @CommandArguments 2>&1
    $exitCode = $LASTEXITCODE
    $output | ForEach-Object { Write-Host $_ }
    if ($exitCode -ne 0) {
        throw "AppCmd failed (exit $exitCode). No further changes will be made."
    }
}

try {
    if (-not (Test-Path -LiteralPath $appCmd)) { throw 'IIS AppCmd was not found.' }
    if (-not (Test-Path -LiteralPath $expectedRoot)) { throw "WinCC Unified WebRH was not found at $expectedRoot" }
    [xml]$configuration = Get-Content -LiteralPath $configFile -Raw
    $expectedFullPath = [IO.Path]::GetFullPath($expectedRoot).TrimEnd('\')
    $matchingApplications = @(
        foreach ($site in $configuration.configuration.'system.applicationHost'.sites.site) {
            foreach ($application in $site.application) {
                foreach ($directory in $application.virtualDirectory) {
                    $physicalPath = [Environment]::ExpandEnvironmentVariables([string]$directory.physicalPath)
                    if ([string]::IsNullOrWhiteSpace($physicalPath)) { continue }
                    $resolvedPath = [IO.Path]::GetFullPath($physicalPath).TrimEnd('\')
                    if ($resolvedPath -ine $expectedFullPath) { continue }
                    $urlPath = ([string]$application.path).TrimEnd('/')
                    if ([string]$directory.path -ne '/') { $urlPath += [string]$directory.path }
                    [pscustomobject]@{
                        ConfigPath = ([string]$site.name + '/' + $urlPath.Trim('/')).TrimEnd('/')
                        PhysicalPath = $resolvedPath
                    }
                }
            }
        }
    )
    if ($matchingApplications.Count -ne 1) {
        throw "Expected exactly one IIS location for WinCC Unified WebRH; found $($matchingApplications.Count). No changes made."
    }

    $target = $matchingApplications[0]
    Write-Host "Target: $($target.ConfigPath)"
    Write-Host "Files:  $($target.PhysicalPath)"
    $backupName = 'Before-Unified-WebRH-' + (Get-Date -Format 'yyyyMMdd-HHmmss')
    Invoke-AppCmdChecked -CommandArguments @('add', 'backup', $backupName)
    Write-Host "IIS backup created: $backupName"
    Write-Host 'Allowing the modules configuration section only at the WebRH location...'
    # Use the applicationHost.config API rather than AppCmd's effective web
    # configuration loader, which can fail on the existing locked web.config.
    $administrationAssembly = Join-Path $env:windir 'System32\inetsrv\Microsoft.Web.Administration.dll'
    if (-not (Test-Path -LiteralPath $administrationAssembly)) {
        throw 'Microsoft.Web.Administration.dll was not found. No configuration changes made.'
    }
    Add-Type -Path $administrationAssembly
    $serverManager = New-Object Microsoft.Web.Administration.ServerManager
    try {
        $appHostConfiguration = $serverManager.GetApplicationHostConfiguration()
        $modulesSection = $appHostConfiguration.GetSection('system.webServer/modules', $target.ConfigPath)
        $modulesSection.OverrideMode = [Microsoft.Web.Administration.OverrideMode]::Allow
        $serverManager.CommitChanges()
    } finally {
        $serverManager.Dispose()
    }
    [xml]$savedConfiguration = Get-Content -LiteralPath $configFile -Raw
    $verifiedLocation = @($savedConfiguration.configuration.location | Where-Object {
        [string]$_.path -ieq $target.ConfigPath -and
        [string]$_.overrideMode -ieq 'Allow' -and
        $_.'system.webServer'.modules -ne $null
    })
    if ($verifiedLocation.Count -eq 0) {
        throw 'The expected scoped modules allowance was not found after saving. Stop and report this output.'
    }
    Write-Host 'Verified: modules override is allowed in applicationHost.config for this WebRH location.'
    Write-Host 'DONE. Refresh the WebRH browser page. If a new error appears, capture its code and Config Source.' -ForegroundColor Green
    Write-Host 'Authentication, HTTPS bindings, firewall rules and other IIS sections were not changed.'
    Write-Host "For administrator recovery only, full IIS backup restore command:"
    Write-Host "  & '$appCmd' restore backup '$backupName'"
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
} finally {
    Read-Host 'Press Enter to close'
}
