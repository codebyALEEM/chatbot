banking_qna = {
    "What are working hours of bank?": "Our branches are open from 9:00 AM to 4:00 PM, Monday to Saturday.",
    "How can I open a savings account?": "You can open a savings account online or by visiting your nearest branch with valid ID proof.",
    "What documents are required for account opening?": "You'll need a government-issued ID, address proof, and a passport-size photo.",
    "How do I apply for a personal loan?": "You can apply online through our loan portal or visit a branch for assistance.",
    "What is the interest rate on savings accounts?": "Our savings account interest rate is currently 3.5% per annum.",
    "How can I block my debit card?": "You can block your card instantly via mobile banking or by calling our 24/7 helpline.",
    "How do I reset my net banking password?": "Visit the login page and click 'Forgot Password' to reset using your registered mobile number.",
    "What is the minimum balance requirement?": "The minimum balance for a regular savings account is ₹5,000.",
    "How do I update my mobile number?": "You can update it via net banking or by submitting a request at your branch.",
    "Can I open a fixed deposit online?": "Yes, fixed deposits can be opened instantly through our mobile or net banking platforms.",
    "How do I check my account balance?": "You can check your balance via mobile banking, net banking, or by sending an SMS.",
    "What are the charges for ATM withdrawals?": "You get 5 free ATM withdrawals per month. Beyond that, ₹20 per transaction applies.",
    "How do I apply for a credit card?": "Visit our credit card section online and fill out the application form. Approval is subject to eligibility.",
    "What is the customer care number?": "You can reach us 24/7 at 1800-123-4567.",
    "How do I close my account?": "Please visit your branch with valid ID and submit an account closure form.",
}

def get_questions():
    return list(banking_qna.keys())

def get_answer(question):
    return banking_qna[question]