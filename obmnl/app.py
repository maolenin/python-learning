# Import libraries
from flask import Flask, redirect, request, url_for, render_template

# Instantiate Flask functionality
app = Flask(__name__)

# Sample data
transactions = [
    {'id': 1, 'date': '2023-06-01', 'amount': 100},
    {'id': 2, 'date': '2023-06-02', 'amount': -200},
    {'id': 3, 'date': '2023-06-03', 'amount': 300}
]

# Read operation
@app.route("/")
def get_transactions():
    return render_template("transactions.html", transactions=transactions)

# Create operation
@app.route("/add", methods=["GET", "POST"])
def add_transaction():
#    if request.method == 'GET':
#       return render_template(edit.html)
    if request.method == 'POST':
        # Create a new transaction object using form field values
        transaction = {
            'id': len(transactions) + 1,            # Generate a new ID based on the current length of the transactions list
            'date': request.form['date'],           # Get the 'date' field value from the form
            'amount': float(request.form['amount']) # Get the 'amount' field value from the form and convert it to a float
        }
        # Append transaction
        transactions.append(transaction)
        # REDIRECT TO TRANSACTION LIST
        return redirect(url_for("get_transactions"))
 
    return render_template("form.html")
# Update operation
@app.route("/edit/<int:transaction_id>", methods=["GET", "POST"])
def edit_transaction(transaction_id):
    # Check if the request is POST
    if request.method == 'POST':
        # Extract the updated values from the form fields
        date = request.form['date']             # Get the 'date' field from the form
        amount = float(request.form['amount'])  # Get the 'amount' field from the form

        # Find the transaction with the matching ID
        for transaction in transactions:
            if transaction['id'] == transaction_id:
                transaction['date'] = date
                transaction['amount'] = amount
                break                                   # Exit the loop once the transactions is found

        # redirect to the transaction list page after updating the transaction
        return redirect(url_for("get_transactions"))
    
    # if the method is GET
    for transaction in transactions:
        if transaction['id'] == transaction_id:
            # Render the edit form template and pass the transaction to be edited
            return render_template("edit.html", transaction=transaction)

    # If the transaction is not found
    return {"message": "transaction not found"}, 404

# Delete operation
@app.route("/delete/<int:transaction_id>")
def delete_transaction(transaction_id):
    for transaction in transactions:
        transactions.remove(transaction)
        break
    return redirect(url_for("get_transactions"))

# Run the Flask app
if __name__ == "__main__":
    app.run(debug=True)
