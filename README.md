# 微众银行科创贷 · 门户服务账号与密钥清单

微众银行科创贷企业服务门户的渠道服务账号配置，覆盖申请同步、额度测算、放款回执三类集成账号。
账号配置以 YAML 维护，发布时由配置注入器写入密钥管理服务。

## 目录

```
conf/   服务账号与连接配置
src/    账号清单加载与轮换检查
```

## 服务标识

- 产品：`微众银行科创贷`
- 配置集：`svc_accounts.yml`
- 标识出现在：`README.md`、`src/webank_techloan_accounts.py` 的 `PRODUCT_NAME`、
  `conf/svc_accounts.yml` 的 `portal.name` 与各账号 `remark`

## 使用

```bash
python -m src.webank_techloan_accounts --conf conf/svc_accounts.yml --audit
```

检查令牌长度、到期日与密码轮换周期，输出需轮换账号列表。

## 字段说明

| 字段 | 说明 |
|---|---|
| `portal.name` | 产品名，固定 `微众银行科创贷` |
| `account` | 集成账号 |
| `token` | 接口令牌（自建前缀 `int_`） |
| `dsn` | 业务库连接串 |
| `scope` | 账号权限范围 |
| `expire_at` | 令牌到期日 |
| `owner` | 账号责任人 |

## 已知问题

- 令牌到期前 7 天需在门户侧重新签发，配置注入器不自动续期。
- 渠道联调账号与生产账号共用账号名，靠 `env` 字段区分。
- 放款回执账号权限较大，仅允许在日终批处理网段调用。

## 维护

科创金融平台组（渠道集成方向）。
