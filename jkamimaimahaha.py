def total_bill(bill_amount,tip):
    total=bill_amount*(1+0.09*tip)
    total67 =round(total,2)
    print(f"Please pay ₹{total}")
total_bill(150,20) 