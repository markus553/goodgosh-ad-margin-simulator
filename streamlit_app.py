import csv
from io import StringIO
from decimal import Decimal, ROUND_DOWN
import streamlit as st
from sensitivity import Inputs

st.set_page_config(page_title="CPA stress test | GOOD GOSH!", layout="wide")
st.caption("GOOD GOSH!  /  PAID SOCIAL PLANNING")
st.title("How much room do you have for returns?")
st.write("Stress-test a planned acquisition cost before setting a first-order ad budget. "
         "Compare a range of return rates rather than relying on one best guess.")
a,b,c = st.columns(3)
with a:
    revenue = st.number_input("Revenue per kept order (ex VAT, £)", 0.01, 100000.0, 60.0)
    base = st.number_input("Baseline variable cost per placed order (£)", 0.0, 100000.0, 22.0,
        help="Average cost incurred on each placed order: product, outbound delivery, fulfilment and fees. Do not count an extra return cost here.")
with b:
    returns = st.number_input("Extra net cost per returned order (£)", 0.0, 100000.0, 7.0,
        help="Return shipping and processing, less recoveries or resale value. If recoveries exceed costs, this simplified model is not appropriate.")
    cpa = st.number_input("Planned acquisition cost (£)", 0.0, 100000.0, 27.0)
with c:
    reserve = st.number_input("Required contribution per placed order (£)", 0.0, 100000.0, 5.0)
    orders = st.number_input("Planned placed orders", 1, 1000000, 100)
model = Inputs(*(Decimal(str(x)) for x in (revenue,base,returns,cpa,reserve)), orders)
lo, hi = st.slider("Return rates to compare (%)", 0, 100, (0, 35))
bnd = model.boundary()
if bnd is None:
    st.warning("At your planned CPA you miss the contribution target even with no returns.")
else:
    st.metric("Highest return rate that meets your contribution target",
              f"{(bnd * 100).quantize(Decimal('0.01'), rounding=ROUND_DOWN)}%")
    if Decimal(lo) / 100 > bnd:
        st.warning("Every return rate in the selected range misses the contribution target.")
rows = [model.row(r) for r in range(lo,hi+1)]
cols = ["Break-even CPA","CPA ceiling with reserve","Planned CPA"]
st.line_chart([{"Return rate (%)": r["Return rate (%)"], **{k:float(r[k]) for k in cols}} for r in rows],
              x="Return rate (%)", y=cols, y_label="Cost per acquisition (£)")
st.dataframe([{k: float(v) if isinstance(v, Decimal) else v for k,v in r.items()} for r in rows],
             hide_index=True)
out = StringIO()
writer = csv.DictWriter(out, fieldnames=list(rows[0]))
writer.writeheader()
writer.writerows(rows)
st.download_button("Download these scenarios as CSV", out.getvalue(), "cpa-sensitivity.csv", "text/csv")
st.caption("Assumes full refunds on returned orders. No VAT, fixed overheads or repeat purchases. "
           "A negative CPA ceiling means the economics miss the target before buying ads. "
           "Use rounded figures for display only; the target check uses unrounded calculations.")
st.markdown("[Read GOOD GOSH!’s worked example](https://goodgosh.studio/return-adjusted-ad-budget/) · "
            "[Use the one-scenario break-even calculator](https://goodgosh.studio/ad-break-even-calculator/)")
