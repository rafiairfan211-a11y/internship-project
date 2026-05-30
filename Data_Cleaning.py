import pandas as pd
import matplotlib.pyplot as plt

if __name__ == "__main__":

    print("pandas version:", pd.__version__)
    print("matplotlib version:", plt.matplotlib.__version__)

    df = pd.read_excel("Dataset for Data Analytics.xlsx")
    print("Dataset Loaded Successfully!\n")
  
    print(df.head())
    print(df.info())
    print(df.isnull().sum())
    print(df.duplicated().sum())
    print(df.describe())

    df['CouponCode'] = df['CouponCode'].fillna('No Coupon')

    df.drop_duplicates(inplace=True)

    df = df[df['Quantity'] > 0]
    df = df[df['UnitPrice'] > 0]
    
    print(df.isnull().sum())
    print(df['PaymentMethod'].unique())
    print(df['OrderStatus'].unique())

    df['CalculatedTotal'] = df['Quantity'] * df['UnitPrice']

    mismatch = df[abs(df['TotalPrice'] - df['CalculatedTotal']) > 0.01]

    print(mismatch)

    print("Mean of TotalPrice:", df['TotalPrice'].mean())
    print("Median of TotalPrice:", df['TotalPrice'].median())

    top_product = df['Product'].value_counts().idxmax()

    # Bar Chart
    df['Product'].value_counts().head(10).plot(kind='bar', color='cyan',edgecolor='black')
    plt.title("Top Selling Products")
    plt.xlabel("Products")
    plt.ylabel("Count")
    plt.xticks(rotation=45)
    plt.show()

    # Line Chart
    df['Product'].value_counts().plot(kind='line')
    plt.title("Product Trend")
    plt.xlabel("Products")
    plt.ylabel("Count")
    plt.show()

    # Pie Chart
    df['PaymentMethod'].value_counts().plot(
        kind='pie',
        wedgeprops={'edgecolor': 'black'},
        autopct='%1.1f%%'
    )
    plt.title("Payment Methods")
    plt.ylabel("")
    plt.show()

    # Histogram
    plt.hist(df['TotalPrice'], bins=20,color='lime', edgecolor='black')
    plt.title("Distribution of TotalPrice")
    plt.xlabel("TotalPrice")
    plt.ylabel("Frequency")
    plt.show()

    # Boxplot
    plt.boxplot(df['TotalPrice'])
    plt.title("Boxplot of TotalPrice")
    plt.ylabel("TotalPrice")
    plt.show()


    Q1 = df['TotalPrice'].quantile(0.25)
    Q3 = df['TotalPrice'].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df['TotalPrice'] < lower) |
        (df['TotalPrice'] > upper)
    ]

    print("\nOutliers using IQR:")
    print(outliers)
   
    print("\nCorrelation Matrix:")
    print(df.corr(numeric_only=True))

    # Scatter Plot
    plt.scatter(df['Quantity'], df['TotalPrice'])
    plt.title("Correlation between Quantity and TotalPrice")
    plt.xlabel("Quantity")
    plt.ylabel("TotalPrice")
    plt.show()

    

    df.to_excel("Final_Cleaned_Dataset.xlsx", index=False)

    print("\nFinal Cleaned Dataset Saved Successfully!")