import pandas as pd
import altair as alt

# Load and filter data
select_city = pd.read_csv("/Users/ychen/Desktop/Project_Final_Version/data/NewData/select_city.csv")
select_city = select_city[select_city["city"].isin(["Austin", "Dallas", "New York", "Miami", "Orlando"])]
select_city["date1"] = select_city["date"]

# Define color scale
city_scale = alt.Scale(
    domain=["Austin", "Dallas", "New York", "Miami", "Orlando"],
    range=["#442288", "#F0B801", "#6CA2EA", "#EB7D5B", "#B5D33D"]
)

# Base chart
base = alt.Chart(select_city).properties(width=300, height=250)

# --- One global MULTI selection ---
selector = alt.selection_point(fields=["city"], empty="all", name="city_select", toggle="true")

# Apartment growth line
lines_apartment = (
    base.mark_line()
    .encode(
        x=alt.X("date:T", title="Date"),
        y=alt.Y("tbrate:Q", title="2-Bedroom Apartment Growth Rate (%)"),
        color=alt.condition(selector, alt.Color("city:N", scale=city_scale), alt.value("lightgray")),
        tooltip=["city", alt.Tooltip("date1:T", title="Date"), "price:N", "tbrate:N"],
    )
    .add_params(selector)
    .properties(width=500, title="2-Bedroom Apartment Growth Rate")
)

# Apartment boxplot
boxes_apartment = (
    base.mark_boxplot()
    .encode(
        x=alt.X("twobed_price:Q", title="2-Bedroom Apartment Avg Price (USD:$)"),
        y=alt.Y("city:O", sort=["Austin", "Dallas", "New York", "Miami", "Orlando"]),
        color=alt.condition(selector, alt.Color("city:N", scale=city_scale), alt.value("lightgray")),
    )
    .properties(title="2-Bedroom Apartment Price Boxplot")
)

# Condo growth line
lines_condo = (
    base.mark_line()
    .encode(
        x=alt.X("date:T", title="Date"),
        y=alt.Y("conrate:Q", title="Condo Growth Rate (%)"),
        color=alt.condition(selector, alt.Color("city:N", scale=city_scale), alt.value("lightgray")),
        tooltip=["city", alt.Tooltip("date1:T", title="Date"), "price:N", "conrate:N"],
    )
    .properties(width=500, title="Condo Growth Rate")
)

# Condo boxplot
boxes_condo = (
    base.mark_boxplot()
    .encode(
        x=alt.X("condo_price:Q", title="Condo Avg Price (USD:$)"),
        y=alt.Y("city:O", sort=["Austin", "Dallas", "New York", "Miami", "Orlando"]),
        color=alt.condition(selector, alt.Color("city:N", scale=city_scale), alt.value("lightgray")),
    )
    .properties(title="Condo Price Boxplot")
)

# Combine into 2x2 grid
fig = alt.vconcat(
    alt.hconcat(lines_apartment, boxes_apartment),
    alt.hconcat(lines_condo, boxes_condo)
).configure_axis(grid=False).configure_title(fontSize=14, anchor="middle")

fig = (
    fig.properties(
        title={
            "text": ["2-Bedroom Apartment Average Price and Growth: 2012-2021"],
            "subtitle": ["Scaled by 5 Potential STEM Cities"],
        }
    )
    .configure_axis(grid=False)
    .configure_title(fontSize=14, anchor="middle")
)

# Save
fig.save("viz_linked.html")




