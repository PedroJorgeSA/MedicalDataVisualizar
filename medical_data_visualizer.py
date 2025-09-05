import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv("medical_examination.csv")

# 2
# calculate their BMI by dividing their weight in kilograms by the square of their height in meters.
# If that value is > 25 then the person is overweight. Use the value 0 for NOT overweight and the value 1 for overweight.
df['overweight'] = np.where(df['weight'] / ((df['height'] / 100) ** 2) > 25, 1, 0)

# 3
# Normalize data by making 0 always good and 1 always bad. If the value of cholesterol
# or gluc is 1, set the value to 0. If the value is more than 1, set the value to 1.
df['cholesterol'] = np.where(df['cholesterol'] == 1, 0, 1)
df['gluc'] = np.where(df['gluc'] == 1, 0, 1)

# 4
# Draw the Categorical Plot in the draw_cat_plot function.
def draw_cat_plot():
    # 5
    # Create a DataFrame for the cat plot using pd.melt with values from cholesterol
    # gluc, smoke, alco, active, and overweight in the df_cat variable.
    
    # 6
    # Group and reformat the data in df_cat to split it by cardio. Show the counts of each
    # feature. You will have to rename one of the columns for the catplot to work correctly.
    
    # 7 Convert the data into long format and create a chart that shows the value counts 
    # of the categorical features using the following method provided by the seaborn library import: sns.catplot().
    
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=['active', 'alco', 'cholesterol', 'gluc', 'overweight', 'smoke'])

    # 8
    g = sns.catplot(
        x='variable',
        hue='value',
        col='cardio',
        data=df_cat,
        kind='count'
    )
    
    # Set ylabel to 'total'
    g.set_ylabels('total')
    
    # Save the figure
    g.fig.savefig('catplot.png')
    return g.fig



# 10
def draw_heat_map():
    # 11
    df_heat = df[
    (df['ap_lo'] <= df['ap_hi']) &  # pressão diastólica <= sistólica
    (df['height'] >= df['height'].quantile(0.025)) &  # altura acima do 2.5%
    (df['height'] <= df['height'].quantile(0.975)) &  # altura abaixo do 97.5%
    (df['weight'] >= df['weight'].quantile(0.025)) &  # peso acima do 2.5%
    (df['weight'] <= df['weight'].quantile(0.975))    # peso abaixo do 97.5%
]

    # 12
    corr = df_heat.corr()
    
    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14
    fig, ax = plt.subplots(figsize=(12, 8))

    # 15
    sns.heatmap(
    corr,
    mask=mask,
    annot=True,       # mostra os valores dentro dos quadrados
    fmt=".1f",        # uma casa decimal
    center=0,         # centraliza o colormap em 0
    cmap='coolwarm',  # cores azul-vermelho
    square=True,      # força o formato quadrado
    linewidths=0.5,   # linhas entre quadrados
    cbar_kws={'shrink': 0.5}, # reduz a barra lateral
    ax=ax
    )

    # 16
    fig.savefig('heatmap.png')
    return fig

