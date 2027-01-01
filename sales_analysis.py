import csv
import os

sales = []

if os.path.exists("sales.csv"):
    with open("sales.csv", "r", newline="") as file:
        reader = csv.DictReader(file)

        for record in reader:
            record["price"] = float(record["price"])
            record["quantity"] = int(record["quantity"])
            record["total_sale"] = float(record["total_sale"])

            sales.append(record)

while True:
    print("\n===== SALES DATA ANALYSIS =====")
    print("1. Add sales Record")
    print("2. View All Sales")
    print("3. Calculate Total Revenue")
    print("4. Find best selling product")
    print("5. calculate average sales")
    print("6. search product")
    print("7. save to CSV")
    print("9. Sales Summary Report")
    print("8. Exit")

    choice = input("Enter your choice:")

    if choice == "1":
      try:
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter quantity sold: "))

        if price < 0 or quantity <= 0 or not name.strip():
            print("Please enter valid product details!")

        else:
            total_sale = price * quantity

            record = {
                "name": name,
                "price": price,
                "quantity": quantity,
                "total_sale": total_sale
            }

            sales.append(record)

            print("Sales record added successfully!")
            print("Total Sale:", total_sale)

      except ValueError:
        print("Invalid input! Please enter numbers correctly.")

    elif choice == "2":
     if not sales:
        print("No sales records found!")

     else:
        for record in sales:
            print("\nProduct Name:", record["name"])
            print("Price:", record["price"])
            print("Quantity:", record["quantity"])
            print("Total Sale:", record["total_sale"])

    elif choice == "3":
       total_revenue = 0

       for record in sales:
        total_revenue += record["total_sale"]

       print("Total Revenue:", total_revenue)

    elif choice == "4":
     if not sales:
        print("No sales records found!")

     else:
        best_selling = sales[0]

        for record in sales:
            if record["quantity"] > best_selling["quantity"]:
                best_selling = record

        print("Best Selling Product:", best_selling["name"])
        print("Quantity Sold:", best_selling["quantity"])

    elif choice == "5":
      if not sales:
        print("No sales records found!")

      else:
        total_revenue = 0

        for record in sales:
            total_revenue += record["total_sale"]

        average_sales = total_revenue / len(sales)

        print("Average Sales:", average_sales)

    elif choice == "6":
      search_name = input("Enter product name to search: ")

      found = False

      for record in sales:
          if record["name"].lower() == search_name.lower():
            print("Product Name:", record["name"])
            print("Price:", record["price"])
            print("Quantity:", record["quantity"])
            print("Total Sale:", record["total_sale"])

            found = True

      if not found:
         print("Product not found!")

    elif choice == "7":
      if not sales:
        print("No sales records to save!")

      else:
        with open("sales.csv", "w", newline="") as file:
            fieldnames = ["name", "price", "quantity", "total_sale"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(sales)

        print("Sales records saved successfully!")

    elif choice == "9":
      if not sales:
        print("No sales records found!")

      else:
        total_revenue = sum(record["total_sale"] for record in sales)
        total_products = len(sales)
        total_quantity = sum(record["quantity"] for record in sales)

        print("\n===== SALES SUMMARY =====")
        print("Total Sales Records:", total_products)
        print("Total Items Sold:", total_quantity)
        print("Total Revenue:", total_revenue)
        print("Average Revenue:", total_revenue / total_products)

    elif choice == "8":
      print("Thank you for using Sales Data Analysis!")
      break

    else:
      print("Feature Coming Soon!")