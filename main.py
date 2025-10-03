# Write code below 💖

import csv

# Open the magical booklist (CSV file)
csv_file_path = 'Bestseller - Sheet1.csv'

best_selling_book = None
max_sales = 0

with open(csv_file_path, 'r', encoding='utf-8') as file:
  csv_reader= csv.reader(file)

  file.readline()

  for row in csv_reader:
    sales= float(row[4])

    if sales > max_sales:
      max_sales = sales
      best_selling_books= row
  
output_file_path = 'bestseller_info.csv'
with open(output_file_path, 'w', newline='') as output_file:
  csv_writer = csv.writer(output_file)
  
  # Write header
  csv_writer.writerow(['Book', 'Author', 'Sales in Millions'])
  
  # Write best-selling book info
  csv_writer.writerow([best_selling_book[0], best_selling_book[1], best_selling_book[4]])

# Bonus: Print confirmation message
print('Bestselling info written to', output_file_path)
