# 审计分段与冷库交接
每段用 `host`、`boot`、闭区间 `begin..end`、`previous` 和 `digest` 标识，摘要对 `raw_hex` 解码字节计算。相邻分段的序号必须恰好相接并引用实际前段。 `witness` 锚定的是某发布者在某一启动代次和范围内见证的头分段，明确撤销只影响相符意见。受见证的头必须能逆向接到该见证开始的分段边界。多个仍有效见证对同段冲突时保留冲突状态，两条链一致的前缀仍可核验。未获有效见证的叉段不提供替代来源。
`storage` 对具体摘要记录 `accepted`、`readback` 或 `unavailable`。 `holds` 区间与分段有交集时，整段暂不能清，冷库保存及审计交付可继续。 `cleanup` 用对应分段摘要回报清理尝试，`unknown` 表示可能已清理，`effective` 确认生效。送件和撤回的对应范围按历史 `deliveries` 记录。

对端操作与随请求提供的业务键如下。完整请求还带有交换协议的 id。

- `copy-to-vault` 对应 `host`、`boot`、`digests`。
- `send-proof` 对应 `recipient`、`host`、`boot`、`digests`。
- `withdraw-proof` 对应 `recipient`、`delivery`、`digests`。
- `reclaim-local` 对应 `host`、`boot`、`digests`。
