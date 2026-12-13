# 环境事实档案·键名册（TK-UNIGW-ENVFACT-20261213-1 S-3）

- 本文件＝环境事实档案**键名册唯一真源**＝契约 `docs/backend-plugin-contract.md` §一
  `env_profile_deps: ["档案键名引用"]` 的**被引用名册**（契约侧零改＝字段增删必经票
  未触发＝本票只落名册不动契约）。
- 三处一体变更纪律＝S-2 码面（`gateway/env_profile.py` 顶层键根 `FULL_KEYS`／
  `AVAIL_KEYS`）＋本名册＋S-4 守卫（`tests/selftest_env_profile.py` T1 逐枚对读，
  漂移即红）；变更任一必须同批改其余两处（沿 render-hint 注记同款三处一体口径）。
- 只列键名／单位／语义／缺省，零策略列＝本册禁出现建议值/阈值/处置语义
  （ENVPROF-SPLIT 收束口径「网关管事实不管优化」在册）。
- 缺省列全册统一＝**读数失败＝键缺席不猜**（禁填零/填默认值，沿「absent → null
  (no infer)」律）。
- **禁并册钉**＝下面两节＝两独立顶层键根，交集必须为空（守卫册 T1＝G7 机械读数）。

## 一、全量册（`full_profile()`·注册期档案语义·ENVPROF-ZONE 在册口径）

| 键 | 类型/单位 | 语义 | 缺省（读数失败） |
|---|---|---|---|
| `cpu_model` | 字符串 | CPU 静态型号（注册期档案＝E4 腿） | 键缺席 |
| `gpu_cards` | 数组（元素 `uuid`/`name`/`mem_total_mib`/`driver_model`） | GPU 卡列表＝身份 uuid（index 非身份不入册，白纸 :246-247）＋显存容量 MiB＋驱动模型 | 键缺席 |
| `ram_total_bytes` | 整数·字节 | RAM 总量（注册期档案＝E1 腿） | 键缺席 |
| `disk_inventory` | 数组（元素 `number`/`bus`/`media`/`model`/`size_bytes`/`drive_letters`） | 盘清单＝总线类型＋快慢介质分类（HDD/SSD＝E3 腿事实分类）＋型号＋容量字节＋挂载字母 | 键缺席 |
| `machine_fingerprint` | 对象（`cpu_model`/`ram_total_bytes`/`gpu_uuids`） | 机器指纹段＝GPU uuid 集＋RAM 总量＋CPU 型号（在场才入段） | 键缺席 |
| `drifts` | 字符串数组 | 指纹漂移降格段＝传入基准与现指纹不符时的差异事实条目（档案照常产出＝永不阻塞＝F-4 同族） | 键缺席（无基准或无漂移） |

## 二、可用量册（`avail_profile()`·运行时门语义·F-8 三分割既裁）

| 键 | 类型/单位 | 语义 | 缺省（读数失败） |
|---|---|---|---|
| `ram_available_bytes` | 整数·字节 | RAM 即时可用量（volatile 读数＝运行时门语义，与全量册禁并读） | 键缺席 |
| `gpu_mem_available_mib` | 数组（元素 `uuid`/`mem_available_mib`） | 每卡显存派生可用＝mem_total − mem_used（两读数在场才派生） | 键缺席 |
| `disk_io_rate_mbs` | 对象（`read_mb_s`/`write_mb_s`） | 盘 IO 速率瞬时值（短窗读数窗＝读数参数非判定线）MB/s | 键缺席 |

（名册完＝两节顶层键根零交集＝禁并册钉在册）
