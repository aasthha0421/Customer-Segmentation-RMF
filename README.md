# 📊 Olist Seller RFM Segmentation

> Segmenting 2,970 e-commerce sellers by behaviour to identify revenue concentration, at-risk sellers, and growth opportunities.

---

## Business Problem

Not all sellers on a marketplace contribute equally. Olist's seller success team needs to know:
- **Who are our most valuable sellers?** (protect them)
- **Who is at risk of leaving?** (re-engage them)
- **Who has growth potential?** (invest in them)

Treating all 2,970 sellers the same wastes resources. RFM segmentation allows targeted, data-driven seller relationship management.

---

## What is RFM?

RFM is a behaviour-based segmentation framework used across e-commerce, fintech, and retail:

| Dimension | Question | In this project |
|---|---|---|
| **R**ecency | How recently did they sell? | Days since last order |
| **F**requency | How often do they sell? | Total number of orders |
| **M**onetary | How much revenue do they generate? | Total sales value (BRL) |

Each seller gets an R, F, and M score (1–5). Combined into an RFM score used to assign segments.

---

## Dataset

**Olist Brazilian E-commerce Dataset** — publicly available on Kaggle.

- 100,000+ orders from 2016–2018
- 2,970 unique sellers
- Tables joined: `orders`, `order_items`, `sellers`

**[Download Dataset on Kaggle →](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)**

---

## Tools & Stack

| Tool | Purpose |
|---|---|
| Python (Pandas) | Data cleaning, RFM score calculation |
| Tableau Public | Interactive dashboard |

---

## RFM Segments Defined

| Segment | RFM Profile | Description |
|---|---|---|
| **Top Seller** | High R, High F, High M | Champions — recent, frequent, high revenue |
| **Loyal Seller** | Mid-High R, High F, Mid M | Consistent performers, growth potential |
| **At-Risk** | Low R, High F, High M | Used to be great — going quiet |
| **Low Activity** | Low R, Low F, Low M | Minimal engagement |
| **Others** | Mixed scores | Irregular behaviour |

---

## Key Findings

### Finding 1 — Revenue is heavily concentrated in Top Sellers
| Segment | Sellers | Revenue (BRL) | Revenue Share |
|---|---|---|---|
| Top Seller | 317 (10.7%) | ₹7.8M | **51%** |
| Loyal Seller | 648 (21.8%) | ₹3.7M | 24% |
| At-Risk | 461 (15.5%) | ₹2.9M | 19% |
| Others | 783 (26.4%) | ₹0.8M | 5% |
| Low Activity | 761 (25.6%) | ₹0.3M | 2% |

> **Top 10.7% of sellers drive 51% of revenue.** Losing even 10% of Top Sellers would materially impact Olist's GMV.

### Finding 2 — 461 At-Risk sellers represent ₹2.9M revenue at stake
At-Risk sellers were previously active (high frequency, high monetary) but have gone quiet recently. This is the highest-priority re-engagement opportunity — they already know the platform and have proven capability.

**Recommendation:** Dedicated account manager outreach to At-Risk sellers. Offer fee reduction for next 90 days to re-activate.

### Finding 3 — 44% of sellers ordered in the last 30 days
The recency distribution shows a sharp spike at 0–30 days then a long tail. Sellers past the **90-day threshold** are classified At-Risk — 461 sellers representing significant revenue.

**Recommendation:** Automated 60-day inactivity alert to seller success team with a pre-written re-engagement email template.

---

## Project Structure

```
olist-rfm-segmentation/
│
├── rfm_segmentation.ipynb         ← Full analysis notebook
├── rfm.csv                        ← Output: sellers with RFM scores + segments
├── Olist_RFM_Dashboard.twbx       ← Tableau packaged workbook
└── README.md
```

---

## Tableau Dashboard

4-chart dashboard built in Tableau Public:

| Chart | Insight |
|---|---|
| Seller Distribution by Segment | Count of sellers per RFM tier |
| Revenue Contribution by Segment | Revenue concentration across tiers |
| Frequency vs Revenue Scatter | Segment separation on performance axes |
| Seller Activity Distribution (Recency) | 90-day churn threshold visualised |

https://public.tableau.com/views/OlistSellerRFMSegmentation/Dashboard2?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link

---

## How to Run

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/olist-rfm-segmentation

# 2. Download Olist dataset from Kaggle and place CSVs in /data folder

# 3. Install dependencies
pip install pandas matplotlib seaborn

# 4. Open notebook
jupyter notebook rfm_segmentation.ipynb

# 5. Run all cells top to bottom
```

---

## RFM Score Calculation (simplified)

```python
# Recency: lower days = better = higher score
df['R_score'] = pd.qcut(df['recency'], 5, labels=[5,4,3,2,1])

# Frequency: higher orders = better = higher score
df['F_score'] = pd.qcut(df['frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])

# Monetary: higher revenue = better = higher score
df['M_score'] = pd.qcut(df['monetary'], 5, labels=[1,2,3,4,5])

# Combined RFM score
df['RFM_score'] = df['R_score'].astype(str) + df['F_score'].astype(str) + df['M_score'].astype(str)
```

---

## Business Recommendations Summary

| Priority | Action | Target Segment | Expected Impact |
|---|---|---|---|
| 🔴 High | Account manager outreach + fee discount | At-Risk (461 sellers) | Recover ₹2.9M revenue at risk |
| 🟠 Medium | VIP programme — early access to features | Top Seller (317 sellers) | Retain 51% of revenue base |
| 🟡 Medium | Onboarding improvement + category training | Low Activity (761 sellers) | Convert to Loyal tier |
| 🟢 Low | Growth incentive programme | Loyal Seller (648 sellers) | Accelerate path to Top Seller |

---

## What I Learned

- How to join multiple e-commerce tables and build a clean seller-level dataset
- RFM methodology used in real CRM and marketing analytics teams
- How to translate segment data into prioritised business actions — not just charts
- Tableau dashboard design: consistent colour coding, KPI cards, reference lines

