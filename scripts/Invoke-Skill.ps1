<#
.SYNOPSIS
PowerShell runner for standalone skill repository ceo-weekly-l10-leadership-meeting.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ceo-weekly-l10-leadership-meeting'
)

$ErrorActionPreference = 'Stop'
$SkillId = '478'
$SkillSlug = 'ceo-weekly-l10-leadership-meeting'
$RepoUrl = 'https://github.com/vbc-official/ceo-weekly-l10-leadership-meeting.git'

$RequiredInputs = @(
    @{ Field = 'Bảng điểm tuần (Weekly Scorecard)'; Detail = '5-15 chỉ số vận hành cốt lõi hàng tuần (doanh số, cash, lead, tỷ lệ lỗi, công nợ...) kèm mục tiêu tuần.' },
    @{ Field = 'Danh sách mục tiêu quý (Rocks)'; Detail = 'Các ưu tiên 90 ngày của từng thành viên ban giám đốc với trạng thái On-track / Off-track.' },
    @{ Field = 'Danh sách việc tuần trước (To-do List)'; Detail = 'Các cam kết hành động 7 ngày được giao từ kỳ họp trước.' },
    @{ Field = 'Danh sách vấn đề tồn đọng (Issues List)'; Detail = 'Các nút thắt, xung đột hoặc cơ hội cần ban giám đốc đưa ra quyết định.' }
)
$Checklist = @(
    'Mẫu Agenda Level 10 Meeting 90 phút kèm bộ đếm thời gian từng phần.',
    'Bảng Scorecard tuần (5-15 chỉ số dẫn dắt) có ngưỡng Xanh/Đỏ rõ ràng.',
    'Biên bản To-do List 7 ngày và Issues List cập nhật sau mỗi cuộc họp.',
    'Bảng theo dõi điểm đánh giá chất lượng họp hàng tuần (mục tiêu >= 8/10).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Điều hành cuộc họp ban giám đốc hằng tuần theo chuẩn Level 10 Meeting'
            Category = 'Chiến lược CEO, Quản trị & Khởi nghiệp'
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
