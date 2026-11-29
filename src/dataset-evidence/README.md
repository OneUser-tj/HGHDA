# dataset-evidence — 证据增强数据集（原当前数据集，未改动）

H-D 正样本由两部分构成（来源 HERB 2.0 数据库 `chedi/api` 接口爬取）：

1. **证据关联**：`drug_paper_disease` 中有临床/实验/文献直接证据的 (h,d) 对 —— 9,588 条（30%），路径推不出来
2. **推断关联**：HERB 2.0 官方 `herb_disease` 统计推断表（Fisher 精确检验 + BH 校正，FDR<0.01，成分/靶点为中间层）—— 22,827 条（70%），恰好都属于路径可推断对

合计 32,415 条正样本（540 herbs × 1329 diseases），负样本池 687,903 对。

爬虫方式：`POST http://herb.ac.cn/chedi/api/`（或镜像 http://47.92.70.12/chedi/api/），`func_name=detail_api`，参数 `key_id`/`label`/`v`；三个关系文件分别来自接口的 `herb_ingredient` / `ingredient_target` / `target_disease` 表。详见仓库根目录 DATASET.md 第 0 节。

## 构成

| 文件 | 内容 | 规模 |
|---|---|---|
| H_D.txt | 证据 + 路径推断正样本 | 32,415 对 |
| negativehdlist.txt | 负样本池（上一版 542 herb 口径生成，与 H_D 无重叠） | 687,903 对 |
| H_C.txt / C_P.txt / P_D.txt | HERB 2.0 关系 | 27,581 / 93,969 / 45,551 |
| compound_embedding-64.txt / protein_low.txt | 成分/蛋白预训练 embedding | 11,669 / 10,933 行 |
| all_protein_sequences.txt | 蛋白序列（embedding 生成用） | — |

对应配置：`HGHDA_evidence.conf`
