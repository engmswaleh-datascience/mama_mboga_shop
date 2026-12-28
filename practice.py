# 5) A boda boda trip costs KES 150. Work out the cost of 3 trips.
cost_per_trip = 150
total_trip_cost = 3 * cost_per_trip
print (f"QN5 - The total cost of the trip: {total_trip_cost}")

#6) Four friends share a KES 2,350 bill. Print each person's share using /, then //. Use % to find the shillings left over.
bill = 2350
friends = 4

share_per_person = bill / friends
print(f"QN6 - Each person share will be: {share_per_person}")

whole_no_share_per_person = bill // friends
print(f"Each person whole number share will be: {whole_no_share_per_person}")

left_over = bill % friends
print(f"The left-over shillings will be: {left_over}")

#7) A hotel packs 47 chapatis in bags of 6. How many full bags are there, and how many chapatis are left over?
total_chapatis_packed = 47
chapatis_per_bag = 6
number_of_fullbags = total_chapatis_packed // chapatis_per_bag
number_of_chapatis_remaining = total_chapatis_packed % chapatis_per_bag

print(f"QN7 - The number of full bags: {number_of_fullbags}")
print(f"The number of remaining chapatis: {number_of_chapatis_remaining}")

#8) You save KES 1,000 at 10% interest a year. Use ** to work out the amount after 3 years, then round it to 2 decimal places.
# Final Amount = Principal * (1 + rate)^years
principal = 1000
rate = 10/100
years = 3
final_amount = principal* (1+rate)**years
final_amount = round(final_amount,2)
print(f"QN8 - The final amount after 3 years is: {final_amount}")

# 9) A class lasts 135 minutes. Convert this to hours and minutes using // and %.
total_class_duration_minutes = 135
number_of_mins_per_hour = 60

class_duration_hours = total_class_duration_minutes // number_of_mins_per_hour
duration_remainder_in_minutes = total_class_duration_minutes % number_of_mins_per_hour

print(f"QN9 - The total duration of the class in hours is: {class_duration_hours} hours and {duration_remainder_in_minutes} minutes")

# 10) Predict the result first, then run it: 10 + 4 * 2 ** 2 and (10 + 4) * 2 ** 2. Explain the difference in a comment.
equation1 = 10 + 4 * 2 ** 2
equation2 = (10 + 4) * 2 ** 2
print(f"QN10 - The results of 1st equation is {equation1} and the results of the 2nd equation is {equation2}")
# The result of the 1st equation is 26 because of BODMAS, the exponential expcomes first, then multiplication and then addition
# The result of the 2nd equation is 56 because the bracket comes first, then exponential and then multiplication

#Section C: String methods
# 11. name = " kAMAU wanjiru ". Clean it to Kamau Wanjiru using .strip() and .title(). Print its length before and after cleaning.
name = " kAMAU wanjiru "
print (len(name))
clean_name = name.strip().title()
print(len(clean_name))

# 12. email = "Amina.Otieno@LuxDevHQ.com"
#	Convert it to lowercase.
#	Check whether it ends with .com.
#	Use .find("@") and slicing to print only the username.
email = "Amina.Otieno@LuxDevHQ.com"
lower_email = email.lower()
print(lower_email)
is_email_with_dotcom = email.endswith(".com")
print(is_email_with_dotcom)
position_of = email.find("@")
print(position_of)
username = email[:position_of]
print(username)

# 13) sentence = "python is fun and python is powerful"
sentence = "python is fun and python is powerful"
#	Count how many times python appears.
Number_of_times_python_appears = sentence.count("python")
print(Number_of_times_python_appears)
#	Replace python with Python.
new_sentence_with_replaced_Python = sentence.replace("python", "Python")
print(new_sentence_with_replaced_Python)
#	Split the sentence into words and print how many words there are.
sentence = "python is fun and python is powerful"
words = sentence.split()
print(words)
print(len(words))

# 14) phone = "0712 345 678". Remove the spaces, check that it is all digits with .isdigit(), then change it to the format +254712345678.
phone = "0712 345 678"
new_phone = phone.replace(" ","")
print(new_phone)
is_phone_alldigits = new_phone.isdigit()
print(is_phone_alldigits)
number_without_zero = new_phone[1:10]
print(number_without_zero)
full_phone = "+254" + number_without_zero
print(full_phone)

# 15) Join ["data", "engineering", "cohort", "9"] into data-engineering-cohort-9.
words = ["data", "engineering", "cohort", "9"]
joined_word = "-".join(words)
print(joined_word)

#16) Section D: Mini project – M-Pesa message reader (practice.py)
#QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00.
# Extract the transaction code.
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."
transaction_code = message[:7]
print(transaction_code)

#17) Extract the amount sent and convert it to a number. You'll need to remove the comma.
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."
amount_sent = message[22:30]
amount_sent = float(amount_sent.replace(",",""))
print(amount_sent)

#18) Extract the recipient's name and print it in title case: John Kamau.
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."
recipient = message[39:49]
recipient = recipient.title()
print(recipient)

# 19) Extract the new balance and the transaction cost as numbers.
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."
new_balance = message[109:117]
new_balance = new_balance.replace(",","")
numerical_balance = float(new_balance)
transaction_cost = message[140:145]
numerical_transaction_cost = float(transaction_cost)
print(f"The new balance is: {numerical_balance} and the transaction costs is: {numerical_transaction_cost}")

# 20) Work out the balance before the transaction (new balance + amount + cost).
message = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."
amount_sent = message[22:30]
amount_sent = amount_sent.replace(",","")
numerical_amount_sent = float(amount_sent)
amount_before_transaction = numerical_balance+numerical_amount_sent+numerical_transaction_cost
print(f"QN20 - This is the balance before the transaction: {amount_before_transaction}")

#21) Work out the transaction cost as a percentage of the amount sent, rounded to 2 decimal places.
numerical_transaction_cost = float(transaction_cost)
numerical_amount_sent = float(amount_sent)
transaction_cost_as_a_percentage = round((numerical_transaction_cost/numerical_amount_sent)*100,2)
print(f"QN21 - The transaction cost as a percentage is: {transaction_cost_as_a_percentage}")

#22) Print clean summary using f-strings
print("QN22        Summary")
print(f"Code:      {transaction_code}")
print(f"Sent to:   {recipient}")
print(f"Amount sent:    KES {amount_sent}")
print(f"Cost:      KES {transaction_cost} ({transaction_cost_as_a_percentage}%)")
print(f"Before:    KES {amount_before_transaction}")
print(f"After:     KES {new_balance}")

# Replace the first line with input() so a user can paste any similar confirmation text:
# Keep the rest of the code identical to generate the same summary for the pasted message.

message = input("Paste M-Pesa confirmation message: ").strip()

# 1. Transaction code
code = message.split()[0]

# 2. Amount sent (between "Ksh" and " sent to ")
amount_start = message.find("Ksh") + len("Ksh")
amount_end = message.find(" sent to ", amount_start)
amount = float(message[amount_start:amount_end].replace(",", ""))

# 3. Recipient name (after " sent to ", before the phone number token)
recipient_start = amount_end + len(" sent to ")
recipient_section = message[recipient_start:]
name_parts = []
for token in recipient_section.split():
    if token[0].isdigit():
        break
    name_parts.append(token)
recipient = " ".join(name_parts).title()

# 4. New balance
bal_marker = "New M-PESA balance is Ksh"
bal_start = message.find(bal_marker) + len(bal_marker)
bal_end = message.find(". Transaction cost", bal_start)
new_balance = float(message[bal_start:bal_end].replace(",", ""))

# 5. Transaction cost
cost_marker = "Transaction cost, Ksh"
cost_start = message.find(cost_marker) + len(cost_marker)
cost_end = message.find(".", cost_start)
cost = float(message[cost_start:cost_end].replace(",", ""))

# 6. Calculations
before_balance = new_balance + amount + cost
cost_pct = round((cost / amount) * 100, 2)

# 7. Summary output
print(f"Code:      {code}")
print(f"Sent to:   {recipient}")
print(f"Amount:    KES {amount:,.2f}")
print(f"Cost:      KES {cost:,.2f} ({cost_pct:.2f}%)")
print(f"Before:    KES {before_balance:,.2f}")
print(f"After:     KES {new_balance:,.2f}")
