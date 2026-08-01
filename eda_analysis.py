import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os
analysis=pd.read_csv("df.csv")
print(analysis.head(2))

# 1. to sea all columns list
print(analysis.columns.tolist())


#                    Task 1: Top 5 Payment Methods
Task1=analysis["payment_type"].value_counts()
print(Task1)


# 3.                   seaborn countplot
sns.set_theme(style="whitegrid")
sns.countplot(data=analysis,x="payment_type",order=Task1.index,palette="viridis",hue="payment_type")
plt.xticks(fontsize=12)
plt.xlabel("Payment_Type")
plt.ylabel("Total Orders")
plt.title("Top Payment Methods in Olist",fontsize=14,fontweight="bold")
plt.show()


#                   Task 2: Freight Value (Delivery Fee) Stats
task2=analysis["freight_value"].agg(["mean","max","min","median"])
print(task2)



#                   Task 3: Rating Distribution

print(analysis['review_score'].value_counts().sort_index(ascending=False))

plt.figure(figsize=(6, 4))
sns.countplot(data=analysis, x='review_score', palette='viridis',hue="review_score")
plt.title("Review Score Distribution (1 to 5 Stars)", fontsize=14)
plt.xlabel("Review Score")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


#   Task 4: Question (Product Category Analysis)
# 1. Pehle Top 10 categories ke naam nikal liye
top_10_names = analysis["product_category_name_english"].value_counts().head(10).index

# Plot setup
sns.set_theme(style="darkgrid")
plt.figure(figsize=(10, 5))

# 2. countplot use kiya aur order parameter me top_10_names pass kar diye
sns.countplot(
    data=analysis, 
    y="product_category_name_english", 
    order=top_10_names, 
    palette="Set3",hue="product_category_name_english"
)

plt.title('Top 10 Selling Product Categories', fontsize=12)
plt.xlabel('Order Count', fontsize=12)
plt.ylabel('Category Name', fontweight="bold", fontsize=14)

plt.tight_layout()
plt.show()




#Task 5: Product Price vs Freight Value (Scatter Plot / Correlation Analysis)
correlation=analysis["price"].corr(analysis["freight_value"])
print(correlation)

sns.set_theme(style="whitegrid")
plt.figure(figsize=(10,5))
sns.scatterplot(data=analysis,x="price",y="freight_value",size="price",hue="price")
plt.title('Product Price vs Freight Value', fontsize=14, fontweight='bold')
plt.xlabel('Product Price (BRL)', fontsize=12)
plt.ylabel('Freight Value / Delivery Fee (BRL)', fontsize=12)
plt.show()



#Task 6: Top Customer States (Geography Analysis)
task6=analysis["customer_state"].value_counts().head(10)
print(task6)

sns.set_theme(style="darkgrid")
plt.figure(figsize=(10,5))
sns.countplot(data=analysis,y="customer_state",order=task6.index,palette="Set3",hue="customer_state")
plt.title("Top 10 States by Order Volume")
plt.xlabel("Number of Orders")
plt.ylabel("State Code")
plt.show()



import matplotlib.pyplot as plt
import seaborn as sns

# Figure size aur overall style setting
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid")

# Customized Box Plot
ax = sns.boxplot(
    x="review_score",  # Column for 1-5 star ratings
    y="price",  # Column for product price
    data=analysis,  # Aapka merged dataframe name
    palette="Blues",  # Modern color palette ('viridis', 'Set2', 'rocket')
    showmeans=True,  # Box ke andar mean (average) marker show karega
    meanprops={
        "marker": "o",
        "markerfacecolor": "red",
        "markeredgecolor": "black",
        "markersize": "7",
    },
    linewidth=1.5,  # Box outlines ko prominent karne ke liye
    flierprops={"marker": "d", "markerfacecolor": "gray", "alpha": 0.5},
)

# Outliers/Extreme values ki waja se y-axis limit limit karna (0 to 500)
plt.ylim(0, 500)

# Titles aur Labels ko customized aur bold banana
plt.title(
    "Price Distribution across Review Scores (1 to 5 Stars)",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
plt.xlabel("Review Score (Rating)", fontsize=12, fontweight="bold")
plt.ylabel("Price ($)", fontsize=12, fontweight="bold")

# Clean appearance ke liye top aur right borders remove karna
sns.despine(top=True, right=True)

plt.show()



