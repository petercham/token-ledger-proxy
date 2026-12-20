# INTK-20261214-ENVREDS 直修输入件（审计发现固化）

- 成文判据＝QA 审计发现（两环境读数对照表＋E1/E2 探针直证链在册＝.collab/returns/qa/QA-RET-20261214-ENVREDS-ROOTCAUSE-v1.md）
- 真根因钉死＝tests 两册夹具未中和 Sampler 首拍暖机态（disk 键＝两拍状态机第二拍产物）；修向 E2 验证＝键集差前弃样暖机拍＝两向不变
- 零契约变更＝只改 tests/ 夹具（monitor_ext/gateway 码面零触）
- 建议写集＝tests/selftest_monitor.py :1494-1526 夹具段＋tests/selftest_observability_container.py sample_json/T5 夹具段
- 验收＝psutil 在岗（.venv）＋缺位（默认 py）两环境各跑两册＝monitor 81/81＋observability 21/21 双向全绿
