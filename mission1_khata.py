

khata={}

def add_due(khata, *entries):

   for name, amount in entries:

        if amount<=0:
            return f"{name} Amount must be grater than 0."
        if name in khata:
            khata[name]=khata[name]+amount
        else:
            khata[name]=amount
       
def pay(khata, name, amount=None): 

    if name in khata:
        if amount==None:
            amount=khata[name]
            khata[name]=khata[name]-amount       
            del khata[name]
            return f"{name} full payment"

        else:
            if khata[name]-amount<=0:
               message= f" {name} Return Amount: {khata[name]-amount}. Thank You"
               del khata[name]
               return message
            else:
                khata[name]=khata[name]-amount 
                return f" Return 0, {name} your due amount:{khata[name]}"

    else:
        return f"{name} no due amount."
    
    
def total_due(khata):

    total_due=0
    for name, due in khata.items():
        total_due = total_due+due
       
    return f"Total Due: {total_due}"

def top_debtor(khata):

    if not khata:
        return "NO DUE AMOUNT"

    top_name =None
    top_amount=0

    for name, due in khata.items():

        if due>top_amount:

            top_name=name
            top_amount=due

    return (top_name,top_amount)         
    

def report(khata):
    message=""
    for name, due in khata.items(): 
         message= message + f"Name: {name} ---- Due Amount:{due} \n"
    return message



add_due(khata,("Rahim",800),("Karim",500))
add_due(khata,("Karim",500),("Sumi",450))
#add_due(khata,("Karim",500))
#add_due(khata,("Rahim",800),("Karim",1200),("Sumi",450))
#print(pay(khata,"Karim",700))
#print(pay(khata,"Sumi"))
#print(pay(khata,"Rahim",1000))

#print(pay(khata,"Jamal",100))
#print(total_due(khata))
#print(top_debtor(khata))

#print(add_due(khata,("Rahim",-50)))

print(report(khata))


