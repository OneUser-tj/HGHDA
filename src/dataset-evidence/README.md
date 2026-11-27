# dataset-evidence — 证据增强数据集（原当前数据集，未改动）

H-D 正样本由两部分构成（来源 HERB 2.0 数据库爬取）：

1. **路径推断**：通过 H-C → C-P → P-D 路径复合可推出的 (h,d) 对 —— 22,827 条（70%）
2. **证据关联**：HERB 2.0 中有直接证据（文献/数据库记录）但走不通路径的 (h,d) 对 —— 9,588 条（30%）

合计 32,415 条正样本（540 herbs × 1329 diseases），负样本池 687,903 对。

## 构成

| 文件 | 内容 | 规模 |
|---|---|---|
| H_D.txt | 证据 + 路径推断正样本 | 32,415 对 |
| negativehdlist.txt | 负样本池（上一版 542 herb 口径生成，与 H_D 无重叠） | 687,903 对 |
| H_C.txt / C_P.txt / P_D.txt | HERB 2.0 关系 | 27,581 / 93,969 / 45,551 |
| compound_embedding-64.txt / protein_low.txt | 成分/蛋白预训练 embedding | 11,669 / 10,933 行 |
| all_protein_sequences.txt | 蛋白序列（embedding 生成用） | — |

对应配置：`HGHDA_evidence.conf`
