from flask import Flask, render_template, request, redirect

app = Flask(__name__)

accounts = []

class Account:
    def __init__(self, acc_no, name, acc_type, balance):
        self.acc_no = acc_no
        self.name = name
        self.acc_type = acc_type
        self.balance = float(balance)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        acc_no = len(accounts) + 1001
        name = request.form['name']
        acc_type = request.form['type']
        balance = request.form['balance']

        accounts.append(Account(acc_no, name, acc_type, balance))
        return redirect('/accounts')

    return render_template('create.html')

@app.route('/deposit', methods=['GET', 'POST'])
def deposit():
    if request.method == 'POST':
        acc_no = int(request.form['acc_no'])
        amount = float(request.form['amount'])

        for acc in accounts:
            if acc.acc_no == acc_no:
                acc.balance += amount
                break

        return redirect('/accounts')

    return render_template('deposit.html', accounts=accounts)

@app.route('/withdraw', methods=['GET', 'POST'])
def withdraw():
    if request.method == 'POST':
        acc_no = int(request.form['acc_no'])
        amount = float(request.form['amount'])

        for acc in accounts:
            if acc.acc_no == acc_no:
                if acc.balance >= amount:
                    acc.balance -= amount
                break

        return redirect('/accounts')

    return render_template('withdraw.html', accounts=accounts)

@app.route('/transfer', methods=['GET', 'POST'])
def transfer():
    if request.method == 'POST':
        sender = int(request.form['sender'])
        receiver = int(request.form['receiver'])
        amount = float(request.form['amount'])

        from_acc = None
        to_acc = None

        for acc in accounts:
            if acc.acc_no == sender:
                from_acc = acc
            elif acc.acc_no == receiver:
                to_acc = acc

        if from_acc and to_acc and from_acc.balance >= amount:
            from_acc.balance -= amount
            to_acc.balance += amount

        return redirect('/accounts')

    return render_template('transfer.html', accounts=accounts)

@app.route('/accounts')
def show_accounts():
    return render_template('accounts.html', accounts=accounts)

if __name__ == '__main__':
    app.run(debug=True)