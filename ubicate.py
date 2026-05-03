import pandas as pd
import plotly.express as px

# Read your CSV
df = pd.read_csv("deans_2025_fall_+_country.csv")

# Count students per country
country_counts = df['Country'].value_counts().reset_index()
country_counts.columns = ['country', 'count']

# Make map
fig = px.choropleth(
    country_counts,
    locations='country',
    locationmode='country names',
    color='count',
    title='USM Students by Country',
    color_continuous_scale='Viridis',  # or 'Plasma', 'Cividis', 'Inferno'
    range_color=[0, max(country_counts['count'])],
    labels={'count': 'Number of Students', 'country': 'Country'}
)

fig.update_layout(
    geo=dict(
        showframe=False,
        showcoastlines=True,
        projection_type='natural earth',  # better than default
        showland=True,
        landcolor='rgb(240, 240, 240)',
        coastlinecolor='rgb(200, 200, 200)'
    ),
    title_x=0.5,
    font=dict(family='Arial', size=12)
)

fig.show()