from flask import Flask,render_template,request
app=Flask(__name__)

def Luhns(cardnumber):    
    checkdigit=int(cardnumber[-1])
    payload=0
    i=0
    for digit in reversed(cardnumber[:-1]):
        temp=int(digit)
        if i%2==0:
            double=temp*2
            if double>9:
                double-=9
            payload+=double
        else:
            payload+=temp
        i+=1
    total=payload+checkdigit
    return total%10==0

@app.route("/",methods=["GET","POST"])
def index():
    if request.method=="POST":
        cardnumber=request.form["cardnumber"].strip()
        if not cardnumber.isdigit():
            return render_template("result.html",result="Invalid Input.Only Digits allowed")
        if Luhns(cardnumber):
            return render_template("result.html",result="Valid Card Number")
        else:
            return render_template("result.html",result="Invalid Card Number")
    return render_template("index.html")
if __name__=="__main__":
    app.run(debug=True)
        