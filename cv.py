import plotly.express as px
import pandas as pd

xeno = pd.read_csv("xeno.csv")
xeno["Date"] = pd.to_datetime(xeno["Date"], format="%m-%d-%Y",errors='coerce')
today = pd.Timestamp.today().normalize()
today_str = today.strftime('%Y-%m-%d')
today_epoch = today.timestamp()
xeno["Days"] = xeno.apply(
    lambda row: (today - row["Date"]).days if row["Days"] == "Ongoing" else int(row["Days"]),
    axis=1
)
xeno["Finish"] = xeno["Date"] + pd.to_timedelta(xeno["Days"], unit="D")
xeno['Label'] = xeno["Type"] + " - " + xeno["Maker"]
xeno['Text'] = xeno["TradeName"] + "<sup>" + xeno["Order"].astype(str) + "</sup>"
fig = px.timeline(
    xeno, x_start="Date", x_end="Finish", y="Label", color="Maker", 
    # text="Text"
)
fig.update_yaxes(autorange="reversed")
fig.update_layout(width=1400)
fig.update_layout(font=dict(size=24))
# fig.update_traces(
#                 textposition='outside',
#                 textfont_size=24, textangle=90,
#                 # insidetextanchor='start'
#                   )
fig.add_vline(
    x=today_str,
    line_width=2,
    line_dash="dash",
    line_color="red"
)
for i, row in xeno.iterrows():
    fig.add_annotation(
        x=row['Finish'],
        y=row['Label'],
        text=row['Text'],
        showarrow=False,
        xanchor='auto',
        yanchor='top',
        font=dict(size=24)
    )
fig.show()
fig.write_image("xeno.png")


xeno_sorted = xeno.sort_values(by='Order')
(xeno_sorted[['Order', 'Reference']])
