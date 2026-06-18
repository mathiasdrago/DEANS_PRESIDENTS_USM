import pandas as pd
import numpy as np
import os
import plotly.express as px
import plotly.graph_objects as go

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Read your CSV
df = pd.read_csv(os.path.join(BASE_DIR, "data", "deans_2025_fall_+_country.csv"))

# Count students per country
country_counts = df['Country'].value_counts().reset_index()
country_counts.columns = ['country', 'count']

# Use a log scale so the color steps spread out more evenly for big differences
country_counts['log_count'] = np.log1p(country_counts['count'])
sorted_counts = sorted(country_counts['count'].unique(), reverse=True)
second_highest = sorted_counts[1] if len(sorted_counts) > 1 else country_counts['count'].max()
second_highest_log = np.log1p(second_highest)
top_count = country_counts['count'].max()
top_country_counts = country_counts[country_counts['count'] == top_count]
rest_country_counts = country_counts[country_counts['count'] < top_count]

# Make map
fig = px.choropleth(
    rest_country_counts,
    locations='country',
    locationmode='country names',
    color='log_count',
    title='USM Students by Country',
    color_continuous_scale=['lightblue', 'darkblue'],
    range_color=[country_counts['log_count'].min(), second_highest_log],
    labels={'log_count': 'Log(Number of Students)', 'country': 'Country', 'count': 'Students'},
    hover_data={'count': True, 'log_count': False}
)

fig.add_trace(
    go.Choropleth(
        locations=top_country_counts['country'],
        locationmode='country names',
        z=[1] * len(top_country_counts),
        colorscale=[[0, 'black'], [1, 'black']],
        showscale=False,
        hovertemplate='Country= %{location}<br>Students= %{customdata[0]}<extra></extra>',
        customdata=top_country_counts[['count']].to_numpy(),
        marker_line_color='white',
        marker_line_width=0.5,
    )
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