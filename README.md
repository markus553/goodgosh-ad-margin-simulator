# GOOD GOSH! CPA stress test

This prototype answers a different question from the one-scenario calculator: how far can returns rise before a planned CPA misses an ecommerce operator's minimum first-order contribution? It plots three CPA lines by return rate and exports the complete scenario range as CSV.

Synthetic example: £60 ex-VAT order, £22 costs incurred per order, £7 additional cost per return, £27 CPA and £5 required contribution. The plan meets the target at up to 8.95% returns (shown rounded down). At 20% returns the £24.60 break-even CPA is £2.40 below the plan, i.e. −£240 over 100 orders.

Run the offline model tests with `python -m unittest -v`. For the interactive app use `python -m pip install -r requirements.txt`, then `streamlit run streamlit_app.py`. Run a real Streamlit UI smoke test before deployment. No live data, no application credentials, no stored form submissions and no custom analytics. On a hosted Streamlit instance inputs are processed on its server; do not enter customer data or confidential figures on a shared public demo.

[Worked example and methodology](https://goodgosh.studio/return-adjusted-ad-budget/)


## Streamlit Community Cloud

Deploy the source from a public GitHub branch by selecting `streamlit_app.py` as the entrypoint; keep `requirements.txt` and `sensitivity.py` beside it. Select Python 3.12 if independently choosing a runtime. No secrets or access to private source are needed. Community Cloud processes inputs in the running service without collecting them in this application; use synthetic or non-confidential values only.

This package is separate from the already-published Apache-2.0 Python calculator release. It does not change the licensing of any other GOOD GOSH! project.
