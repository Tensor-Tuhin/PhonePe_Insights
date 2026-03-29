import matplotlib.pyplot as plt
import seaborn as sns

# Top 10 states
def plot_top_states (df_top_states):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_top_states, x='state', hue='state', y='total_amount', palette='Set1')
    ax.set_xlabel('States')
    ax.set_ylabel('Amount')
    ax.set_title('Top 10 States by Transaction Amount')
    plt.xticks(rotation=90)
    return fig

# Year-wise growth
def plot_year_trend (df_year_trend):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_year_trend, x='year', hue='year', y='yearly_amount', palette='Paired', legend=False)
    ax.set_xlabel('Years')
    ax.set_ylabel('Amount')
    ax.set_title('Yearly Transaction Trend')
    return fig

# Year and quarter-wise trend
def plot_quarter_trend(df_quarter_trend):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_quarter_trend, x='year', y='total_amount', hue='quarter', palette='Dark2')
    ax.set_title('Year and Quarter-wise Trend')
    ax.set_xlabel('Years')
    ax.set_ylabel('Amount')
    return fig

# Transaction category distribution
def plot_txn_cat(df_category):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_category, x='transaction_name', hue='transaction_name', y='total_amount', palette='Set2')
    ax.set_yscale('log')
    ax.set_title('Transaction Category Distribution')
    ax.set_xlabel('Category')
    ax.set_ylabel('Amount')
    return fig

# Top 10 states by category distribution
def plot_state_cat(df_state_category):
    top_states = df_state_category.groupby('state')['total_amount'].sum().sort_values(ascending=False).head(10).index
    df_filtered = df_state_category[df_state_category['state'].isin(top_states)]

    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_filtered, x='state', hue='transaction_name', y='total_amount', palette='tab10')
    ax.set_title('Top 10 states by Category Distribution')
    ax.set_xlabel('States')
    ax.set_ylabel('Amount')
    plt.xticks(rotation=90)
    ax.legend(title='Category', fontsize=8, title_fontsize=9)
    plt.yscale('log')
    return fig

# Bottom states
def plot_bottom_states(df_bottom_states):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_bottom_states, x='state', hue='state', y='total_amount', palette='tab20')
    ax.set_xlabel('States')
    ax.set_ylabel('Amount')
    ax.set_title('Bottom States where Expansion is Required')
    plt.xticks(rotation=45)
    return fig

# State-wise growth
def plot_state_growth(df_state_growth):
    top_states = df_state_growth.groupby('state')['yearly_amount'].sum().sort_values(ascending=False).head(5).index
    df_filtered = df_state_growth[df_state_growth['state'].isin(top_states)]

    fig, ax = plt.subplots(figsize=(12,4))
    sns.lineplot(df_filtered, x='year', hue='state', y='yearly_amount', marker='o')
    ax.set_title('Year-wise Growth of Top 5 States')
    ax.set_xlabel('Years')
    ax.set_ylabel('Amount')
    ax.grid(color='y')
    return fig

# Transaction count vs transaction amount
def plot_count_vs_amount(df_count_vs_amount):
    top_states = df_count_vs_amount.sort_values(ascending=False, by='total_amount').head(10)

    fig, ax1 = plt.subplots(figsize=(12,4))
    # Plotting transaction amount (barplot)
    sns.barplot(top_states, x='state', legend=False, hue='state', y='total_amount', palette='tab20b', ax=ax1)
    ax1.set_title('Transaction Count vs Transaction Amount of Top 10 States by Transaction Amount')
    ax1.set_xlabel('States')
    ax1.set_ylabel('Amount')
    plt.xticks(rotation=90)

    # Plotting transaction count (lineplot)
    ax2 = ax1.twinx()
    sns.lineplot(top_states, x='state', y='total_count', color='black', ax=ax2, marker='o')
    ax2.set_ylabel('Count')
    return fig

# Category growth
def plot_cat_growth(df_category_growth):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.lineplot(df_category_growth, x='year', hue='transaction_name', y='yearly_amount', color='x', marker='o')
    ax.set_xlabel('Years')
    ax.set_ylabel('Amount')
    plt.yscale('log')
    ax.set_title('Category Growth Over Time')
    ax.legend(title='Category', fontsize=8, title_fontsize=9)
    ax.grid()
    return fig

# Top 10 districts
def plot_top_districts(df_top_districts):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_top_districts, x='district', hue='district', y='total_amount', palette='viridis')
    ax.set_xlabel('Districts')
    ax.set_ylabel('Amount')
    ax.set_title('Top 10 Districts by Transaction Amount')
    plt.xticks(rotation=90)
    return fig

# Top 10 pincodes
def plot_top_pincodes(df_top_pincodes):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_top_pincodes, x='pincode', hue='pincode', y='total_amount', legend=False)
    ax.set_xlabel('Pincodes')
    ax.set_ylabel('Amount')
    ax.set_title('Top 10 Pincodes by Transaction Amount')
    return fig

# Top 10 districts by transaction count
def plot_district_count(df_district_count):
    fig, ax = plt.subplots(figsize=(12,4))
    sns.barplot(df_district_count, x='district', hue='district', y='total_count', palette='plasma')
    ax.set_xlabel('District')
    ax.set_ylabel('Amount')
    ax.set_title('Top 10 Districts by Transaction Count')
    plt.xticks(rotation=90)
    return fig