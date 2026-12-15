# 个人化模式清单

`guard.ps1` 内置的是通用规则（私钥、token、邮箱、路径、编号、手机号）。它不可能知道你叫什么、学号多少、住哪，这些要你自己填，而且**只填在本地，不进仓库**。

## 放在哪

`<仓库>\.guard\guard.local.json`，并把这个路径写进 `.gitignore`。

```json
{
  "extra_patterns": [
    { "pattern": "你的真实姓名", "level": "red", "why": "真实姓名" },
    { "pattern": "你的学号", "level": "red", "why": "学号" },
    { "pattern": "你的常用邮箱@", "level": "red", "why": "私人邮箱" },
    { "pattern": "你所在城市或学校全称", "level": "yellow", "why": "可定位信息" }
  ],
  "allow_emails": ["bot@example.com"],
  "skip_paths": ["fixtures/"],
  "allow_lines": ["known-false-positive.md"]
}
```

## 字段说明

`extra_patterns` 用正则，`level` 只接受 `red` 与 `yellow`。`allow_emails` 是明确的例外邮箱。`skip_paths` 整目录跳过。`allow_lines` 按文件跳过，用于处理已知误报，粒度要小，别整目录放行。

## 该填什么

真实姓名与常见缩写、学号与工号、私人邮箱、手机号、具体住址或校区、导师与同事姓名、公司内网域名、家里设备的固定 IP。凡是“看到就知道是谁”的，都算。

## 不该填什么

不要为了省事把 `d:` 或 `http` 这类宽泛模式写进去，那会把整份文档都标红，两三次之后就没人看报了。规则的价值在于稀有，不在于多。
