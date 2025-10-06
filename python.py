import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def read_data():
    "Loads the mobile price data from a CSV file."
    try:
        df=pd.read_csv(r'C:\Users\velayudhan shree\OneDrive\Desktop\Book1.csv')
        return df
    except FileNotFoundError:
        print("Error: file not found. Please make sure the file is in the correct directory.")
        return None


def display_data(df):
    #displaying the data:
    print(df)


def visualize_price_brand(df):
    brand_avg_price=df.groupby('BRAND')['PRICE'].mean()
    print("\nAverage Price by Brand:")
    print(brand_avg_price)
    # Bar graph for average price by Battery
    plt.figure(figsize=(10, 6))
    brand_avg_price.plot.pie(autopct="%.1f%%",figsize=(6,6))
    plt.title('Price Distribution by Brand')
    plt.xlabel('Brands)')
    plt.ylabel('Average Price (₹)')
    plt.xticks(rotation=45)
    plt.show()


def visualize_price_ram(df):
    ram_price=df.groupby('RAM')['PRICE'].mean()
    print("\nAverage price by RAM:")
    print(ram_price)
    # Price distribution with RAM
    sns.scatterplot(data=df, x='RAM', y='PRICE', hue='BRAND')
    plt.figure(figsize=(10, 6))
    plt.title('Price vs. RAM')
    plt.xlabel('RAM')
    plt.ylabel('PRICE)')
    plt.grid(True)
    plt.show()
    # ram_price.plot.pie(autopct="%.1f%%",figsize=(6, 6)) # Remove ylabel for better visualization
    # plt.show()


def visualize_price_battery(df):
    battery_price=df.groupby('BATTERY')['PRICE'].mean()
    print("\nAverage price by Battery")
    print(battery_price)
    # Price distribution with Battery
    sns.barplot(x=battery_price.index, y=battery_price.values, palette='viridis')
    plt.figure(figsize=(10, 6))
    plt.xlabel('Battery Capacity (mAh)')
    plt.ylabel('Average Price (₹)')
    plt.xticks(rotation=45)
    plt.show()


if _name_ == "_main_":
    mobile_df = read_data()
    while True:
        print("\nMobile Price Comparision")
        print("1. Display the dataset")
        print("2. To visualize the data of PRICES with BRAND")
        print("3. To visualize the data of PRICES with RAM")
        print("4. To visualize the data of PRICES with BATTERY")
        print("5. Exit")

        choice = input("Enter your choice of Operations: "))
        if choice=='1':
            display_data(mobile_df)
        elif choice=='2':
            visualize_price_brand(mobile_df)
        elif choice=='3':
            visualize_price_ram(mobile_df)
        elif choice=='4':
            visualize_price_battery(mobile_df)
        elif choice=='5':
            break
        else:
            print("Incorrect Choice")
