import matplotlib.pyplot as plt
import seaborn as sns

# Top states
def plot_ins_top_states(df_top_states_ins):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_top_states_ins, x='state', y='total_amount', hue='state', palette='Accent')
    ax.set_title('Top 10 States by Insurance Amount')
    ax.set_xlabel('States')
    ax.set_ylabel('Insurance Amount')
    plt.xticks(rotation=90)
    return fig

# Bottom states
def plot_ins_bottom_states(df_bottom_states_ins):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_bottom_states_ins, x='state', y='total_amount', hue='state', palette='Dark2')
    ax.set_title('Bottom States by Insurance Amount')
    ax.set_xlabel('States')
    ax.set_ylabel('Insurance Amount')
    plt.xticks(rotation=90)
    return fig

# Year-quarter-wise trend
def plot_ins_year_quarter(df_ins_trend):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_ins_trend, x='year', y='total_amount', hue='quarter', palette='Set1')
    ax.set_title('Year-Quarter-wise Trend by Insurance Amount')
    ax.set_xlabel('Years')
    ax.set_ylabel('Insurance Amount')
    return fig

# Top districts
def plot_ins_top_districts(df_top_districts_ins):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_top_districts_ins, x='district', y='total_amount', hue='district', palette='Set2')
    ax.set_title('Top 10 Districts by Insurance Amount')
    ax.set_xlabel('Districts')
    ax.set_ylabel('Insurance Amount')
    plt.xticks(rotation=90)
    return fig

# Top pincodes
def plot_ins_top_pincodes(df_top_pincodes_ins):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_top_pincodes_ins, x='pincode', y='total_amount', hue='pincode', legend=False)
    ax.set_title('Top 10 Pincodes by Insurance Amount')
    ax.set_xlabel('Pincodes')
    ax.set_ylabel('Insurance Amount')
    return fig

# State-wise growth
def plot_ins_state_growth(df_state_growth_ins):
    top_states = df_state_growth_ins.groupby('state')['total_amount'].sum().nlargest(5).index
    df_filtered = df_state_growth_ins[df_state_growth_ins['state'].isin(top_states)]

    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_filtered, x='year', y='total_amount', hue='state')
    ax.set_title('State-wise Growth by Insurance Amount')
    ax.set_xlabel('Years')
    ax.set_ylabel('Insurance Amount')
    return fig

# Insurance Penetration
def plot_insurance_penetration(df_ins_penetration):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_ins_penetration, x='state', y='insurance_penetration', hue='state', palette='twilight')
    ax.set_title('Top 10 States by Insurance Penetration')
    ax.set_xlabel('States')
    ax.set_ylabel('Insurance Penetration (%)')
    plt.xticks(rotation=90)
    return fig