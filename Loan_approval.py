# Loan Approval System

print("Welcome to Loan Approval System")

# User Inputs
name = input("Enter Applicant Name: ")
age = int(input("Enter Age: "))
salary = float(input("Enter Monthly Salary: "))
credit_score = int(input("Enter Credit Score: "))
existing_loans = int(input("Enter Existing Loans Count: "))
employment_status = input("Enter Employment Status (employed/unemployed): ").lower()
loan_amount = float(input("Enter Loan Amount Required: "))

# Loan Validation
if age < 21 or age > 60:
    print("Rejected: Age criteria not satisfied")

elif salary <= 40000:
    print("Rejected: Salary is too low")

elif credit_score < 750:
    print("Rejected: Poor credit score")

elif existing_loans >= 2:
    print("Rejected: Too many existing loans")

elif employment_status != "employed":
    print("Rejected: Applicant is unemployed")

elif loan_amount > (salary * 10):
    print("Rejected: Loan amount exceeds eligibility")

else:
    print("Loan Approved")

# Applicant Summary
print("\n Applicant Summary")
print("----------------------------")
print(" Name:", name)
print(" Age:", age)
print(" Salary:", salary)
print(" Credit Score:", credit_score)
print(" Existing Loans:", existing_loans)
print(" Employment Status:", employment_status)
print(" Loan Amount:", loan_amount)