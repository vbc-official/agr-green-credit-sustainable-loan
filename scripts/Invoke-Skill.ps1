<#
.SYNOPSIS
PowerShell runner for standalone skill repository agr-green-credit-sustainable-loan.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/agr-green-credit-sustainable-loan'
)

$ErrorActionPreference = 'Stop'
$SkillId = '398'
$SkillSlug = 'agr-green-credit-sustainable-loan'
$RepoUrl = 'https://github.com/vbc-official/agr-green-credit-sustainable-loan.git'

$RequiredInputs = @(
    @{ Field = 'Mục đích & quy mô vốn vay'; Detail = 'Nhu cầu vốn đầu tư (CAPEX/Vốn lưu động), mục đích sử dụng vốn (dự án xanh cụ thể hay vốn chung gắn với cam kết ESG).' },
    @{ Field = 'Hồ sơ pháp lý & E&S'; Detail = 'Giấy phép môi trường/Đăng ký môi trường, chứng nhận VietGAP/GlobalG.A.P/Organic/ISO 14001 hiện có.' },
    @{ Field = 'Dữ liệu tài chính & dòng tiền'; Detail = 'Báo cáo tài chính 2-3 năm gần nhất, phương án kinh doanh và nguồn trả nợ dự kiến.' },
    @{ Field = 'Số liệu tác động môi trường'; Detail = 'Lượng điện/nước tiết kiệm dự kiến, lượng phát thải KNK giảm được hoặc diện tích canh tác bền vững mở rộng.' }
)
$Checklist = @(
    'Bản Thuyết minh Dự án Tín dụng xanh (Green Project Brief) định lượng tác động môi trường',
    'Bảng thiết kế chỉ số KPI và Mục tiêu bền vững (SPTs) cho khoản vay SLL',
    'Checklist hồ sơ môi trường bắt buộc theo Thông tư 17/2022/TT-NHNN',
    'Mẫu Báo cáo sử dụng vốn và tác động môi trường gửi ngân hàng hàng năm'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn bị hồ sơ tiếp cận Tín dụng xanh và khoản vay liên kết bền vững'
            Category = 'Nông nghiệp, OCOP, HTX & ESG Xanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
