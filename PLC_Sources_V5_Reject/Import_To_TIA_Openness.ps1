<#
.SYNOPSIS
    Tu dong import FB_RouteAndReject.scl va FC_ApplyRecipe_V5.scl vao du an TIA Portal V20 bang TIA Openness.
.NOTES
    Yeu cau: Tai khoan Windows phai thuoc nhom "Siemens TIA Openness" (sau khi them nhom can Sign out / Sign in lai).
    Them nhom (chay PowerShell voi quyen Administrator):
      Add-LocalGroupMember -Group "Siemens TIA Openness" -Member "$env:USERNAME"
#>
param(
    [string]$ProjectPath = "c:\Users\duc\projects\Hust\HMI\Nhom2_FactoryIO_Template_S7-1200_V20_Version1\Nhom2_FactoryIO_Template_S7-1200_V20_Version1.ap20",
    [string]$SourceDir   = "c:\Users\duc\projects\Hust\HMI\PLC_Sources_V5_Reject"
)

$ErrorActionPreference = "Stop"
$dllPath = "C:\Program Files\Siemens\Automation\Portal V20\PublicAPI\V20\Siemens.Engineering.dll"
if (-not (Test-Path $dllPath)) {
    throw "Khong tim thay Siemens.Engineering.dll tai: $dllPath"
}

Add-Type -Path $dllPath
Write-Host "Dang mo TIA Portal V20 (Openness WithUserInterface)..."
$tia = New-Object Siemens.Engineering.TiaPortal([Siemens.Engineering.TiaPortalMode]::WithUserInterface)
$project = $tia.Projects.Open((New-Object System.IO.FileInfo($ProjectPath)))

$plcSoftware = $null
foreach ($dev in $project.Devices) {
    foreach ($item in $dev.DeviceItems) {
        $sw = $item.GetService([Siemens.Engineering.HW.Features.SoftwareContainer])
        if ($sw -and $sw.Software -is [Siemens.Engineering.SW.PlcSoftware]) {
            $plcSoftware = $sw.Software
            break
        }
    }
    if ($plcSoftware) { break }
}

if (-not $plcSoftware) {
    throw "Khong tim thay PLC Software trong du an."
}

$extGroup = $plcSoftware.ExternalSourceGroup
foreach ($sclName in @("FB_RouteAndReject.scl", "FC_ApplyRecipe_V5.scl")) {
    $fullPath = Join-Path $SourceDir $sclName
    $existing = $extGroup.ExternalSources.Find($sclName)
    if ($existing) { $existing.Delete() }
    Write-Host "Importing $sclName..."
    $src = $extGroup.ExternalSources.CreateFromFile($sclName, $fullPath)
    $src.GenerateBlocksFromSource()
}

$project.Save()
Write-Host "Da import xong FB_RouteAndReject va FC_ApplyRecipe_V5 vao PLC_1 va luu du an!"
