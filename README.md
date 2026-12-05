# 💧 Water Quality NH4 Time-Series Analysis (1996–2019)

> 基于 Python（`pandas` + `matplotlib`）的 1996–2019 年地表水氨氮（`NH4`）长期监测数据清洗、站点筛选与安全阈值异常可视化分析项目。

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/Data-pandas-150458?logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/Viz-matplotlib-11557c)

---

## 项目背景

水体氨氮（NH4）浓度是衡量地表水富营养化与有机污染的重要理化指标。本项目对跨越 **24 年（1996–2019）** 的多监测站点原始水质记录（`PB_1996_2019_NH4.csv`）进行数据解析、时间序列排序、重点高污染监测站（32 号站）提取，并结合安全阈值参考线（`0.5 mg/L`）直观定位超标区间与长期演变趋势。

---

## 数据字段说明

文件：`PB_1996_2019_NH4.csv`（分号 `;` 分隔）

| 字段 | 含义 | 示例 |
| :--- | :--- | :--- |
| `ID_Station` | 水质监测站点编号 | `32` |
| `Date` | 采样日期（`DD.MM.YYYY`） | `14.05.1997` |
| `NH4` | 氨氮浓度（`mg/L`） | `0.232` |
| `Distance` | 监测点距离参数 | `0.5` |

---

## 分析流程

1. **数据读取与清洗**：解析分号分隔 CSV，使用 `pd.to_datetime(..., format='%d.%m.%Y', errors='coerce')` 统一日期格式并安全处理异常时间戳。
2. **站点聚焦与时序排序**：筛选重点站点 `ID_Station == 32`，按 `Date` 升序排列确保折线图时序连续无折返。
3. **可视化与阈值标注**：配置中文显示字体，绘制 1996–2019 年 NH4 浓度演变曲线，并叠加 `0.5 mg/L` 红色虚线作为安全警戒基准线。

---

## 本地运行

```bash
pip install -r requirements.txt
python Water_NH4_predict.py
```

---

## License

MIT
