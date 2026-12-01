# Telecom Revenue

Independent, AI-assisted portfolio demonstration using synthetic data, not employer records.

## Run
`pip install -r requirements.txt` then `python analysis.py`. SQL runs in SQLite.

## Results
```
month,revenue,active_subscribers,weighted_arpu,growth
2025-01,94475,3300,28.62878787878788,
2025-02,183792,4553,40.367230397540084,0.9454035459116168
2025-03,176826,4233,41.773210489014886,-0.03790154087229036
2025-04,107780,3443,31.304095265756608,-0.3904742515240971
2025-05,185947,3900,47.678717948717946,0.7252458712191501
2025-06,234275,4586,51.08482337549062,0.2599020150903215
2025-07,189901,4640,40.92693965517241,-0.18940988154946115
2025-08,188906,3493,54.081305468079016,-0.005239572198145304
2025-09,192776,4026,47.88276204669647,0.02048637946915388
2025-10,146545,3328,44.03395432692308,-0.23981719716147243
2025-11,178073,4382,40.63738019169329,0.2151421065201815
2025-12,177624,4563,38.92702169625247,-0.002521437837291418
```

![Analysis chart](chart.png)

## Recommendation
Compare monthly revenue and weighted ARPU; investigate segment mix before attributing changes to pricing.

## Power BI build guide
Import data.csv as Data (for quality project use clean.csv). Create a table or bar chart using the fields in results.csv; add the following measure(s). This is a guide, not a native PBIX file.
```dax
Revenue = SUM(Data[revenue])
Weighted ARPU = DIVIDE([Revenue], SUM(Data[active_subscribers]))
```

## Limitations
Synthetic sample; results are illustrative and cannot establish real business impact.
