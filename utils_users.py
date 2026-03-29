import matplotlib.pyplot as plt
import seaborn as sns

# Top states
def plot_user_top_states(df_users):
    top_states = df_users.sort_values(ascending=False, by='total_users').head(10)

    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(top_states, x='state', y='total_users', hue='state', palette='magma')
    ax.set_title('Top 10 States by User Count')
    ax.set_xlabel('States')
    ax.set_ylabel('Users')
    plt.xticks(rotation=90)
    return fig

# Bottom states
def plot_user_bottom_states(df_users):
    bottom_states = df_users.sort_values(by='total_users').head(10)

    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(bottom_states, x='state', y='total_users',hue='state')
    ax.set_title('Bottom States where Expansion is Required')
    ax.set_xlabel('States')
    ax.set_ylabel('Users')
    plt.xticks(rotation=90)
    return fig

# User vs App opens
def plot_user_app_opens(df_engagement):
    top_states = df_engagement.sort_values(ascending=False, by='total_opens').head(10)

    # Scaling the columns of total_opens and total_users to 0-1
    top_states['total_users'] = top_states['total_opens']/top_states['total_opens'].max()
    top_states['total_opens'] = top_states['total_opens']/top_states['total_opens'].max()

    fig, ax1 = plt.subplots(figsize=(10,4))
    sns.barplot(top_states, x='state', y='total_opens', ax=ax1, hue='state', palette='plasma')
    ax1.set_title('Registered Users vs App-Opens')
    plt.xticks(rotation=90)
    ax1.set_xlabel('States')
    ax1.set_ylabel('Total App Opens (bar)')

    ax2 = ax1.twinx()
    sns.lineplot(top_states, x='state', y='total_users', color='black', ax=ax2, marker='o')
    ax2.set_ylabel('Total Users (line)')

    return fig

# Top 10 states by engagement ratio
def plot_user_engagement_ratio(df_ratio):
    top_states = df_ratio.sort_values(ascending=False, by='engagement_ratio').head(10)

    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(top_states, x='state', y='engagement_ratio', hue='state', palette='cividis')
    ax.set_title('Top 10 States by Engagement Ratio')
    ax.set_xlabel('States')
    ax.set_ylabel('Engagement Ratio')
    plt.xticks(rotation=90)
    return fig

# Bottom states by engagement ratio
def plot_user_bottom_engagement_ratio(df_ratio):
    bottom_states = df_ratio.sort_values(by='engagement_ratio').head(10)

    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(bottom_states, x='state', y='engagement_ratio', hue='state', palette='tab20c')
    ax.set_title('Bottom States by Engagement Ratio')
    ax.set_xlabel('States')
    ax.set_ylabel('Engagement Ratio')
    plt.xticks(rotation=90)
    return fig

# Year wise growth of top 5 states 
def plot_user_state_growth(df_growth):
    top_states = df_growth.groupby('state')['total_users'].sum().sort_values(ascending=False).head(5).index
    df_filtered = df_growth[df_growth['state'].isin(top_states)]

    fig, ax = plt.subplots(figsize=(10,4))
    sns.lineplot(df_filtered, x='year', y='total_users', hue='state', marker='o')
    ax.set_title('Year-wise Growth of Top 5 States')
    ax.set_xlabel('Years')
    ax.set_ylabel('Users')
    ax.grid(color='y')
    return fig

# Top districts
def plot_user_districts(df_district):
    fig, ax = plt.subplots(figsize=(10,4))
    sns.barplot(df_district, x='district', y='total_users', hue='district', palette='Paired')
    ax.set_title('Top 10 Districts')
    ax.set_xlabel('Districts')
    ax.set_ylabel('Users')
    plt.xticks(rotation=90)
    return fig