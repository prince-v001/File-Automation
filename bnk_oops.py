import mysql.connector
from datetime import date
import random
conn = mysql.connector.connect(host = "localhost" , user = "root" , password = "root" , database = "bank")
cursor = conn.cursor()

class Admin_details:
    def __init__ (self , admin_id ,name ,password):
        self.admin_id = admin_id
        self.name = name
        self.password = password
    def show(self):
            flag = True
            cursor.execute (
                "select  admin_id ,name from admin where admin_id = %s", (self.admin_id,)
            )
            result = cursor.fetchone()
            if result:
                print("------>>ADMIN DETAILS<<-------")
                print(f"Admin ID :{ result[0]}\nAdmin Name :{result[1]}" )
                print("--------x--------")
                flag = False
                return flag
            else:
                print("Admin Account Not Found!")
                print("---------------------x-----------------------")
class admin_function(Admin_details):
    def function_perform(self , fun):
        if fun == "check customer details":
            print("---------------------------------------------")
            try:
                acc_number = int(input("Enter Customer Account Number :"))
                print("")
            except Exception as v :
                print(v)
            cursor.execute("select name , account_number , phone_number , age , adress  from customers where account_number = %s", (acc_number,))
            result = cursor.fetchone()
            if result:
                print("------>>CUSTOMER ACCOUNT DETAILS<<-------")
                print(f"Customer Name :{ result[0]}\nCustomer Account Number :{result[1]}\nCustomer Phone Number :{result[2]}\nCustomer Age :{result[3]}\nCustomer Address :{result[4]}" )
                print("--------x--------")
            else:
                print("Account Not Found!")
                print("---------------------x-----------------------")
        elif fun == "delete account":
            print("------------------------------------------")
            try:
                acc_number = int(input("Enter Customer Account Number :"))
                print("")
            except Exception as v :
                print(v)
            cursor.execute("select account_number , pass_key from customers where account_number = %s", (acc_number,))
            result = cursor.fetchone()
            if result:
                if result[0] == acc_number:
                    unique_pass = input("Enter Customer's Unique PassKey :")
                    if result[1] == unique_pass:
                        cursor.execute("select name , account_number , phone_number , age , adress  from customers where pass_key = %s", (unique_pass,))
                        result1 = cursor.fetchone()
                        print("------>>ACCOUNT TO BE DELETED<<-------")
                        print(f"Customer Name :{ result1[0]}\nCustomer Account Number :{result1[1]}\nCustomer Phone Number :{result1[2]}\nCustomer Age :{result1[3]}\nCustomer Address :{result1[4]}" )
                        assurance = input("-------> Are You Sure You Want To Delete The USer's Account (YES/NO) :").lower()
                        if assurance == "yes":
                            sql = "delete from customers where pass_key = %s"
                            values = (unique_pass,)
                            cursor.execute(sql , values)
                            conn.commit()
                            print("----->> Account Deleted Successfully !")
                            print("-----------------------------x---------------------------------------------")

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
class Customer_details:
    def __init__(self , name , acc_number  ):
        self.name = name
        self.acc_number = acc_number
    def show(self):
        flag = True
        cursor.execute (
            "select name , account_number  , phone_number , age , adress from customers where account_number = %s", (self.acc_number,)
        )
        result = cursor.fetchone()
        if result:
            print("------>>CUSTOMER ACCOUNT DETAILS<<-------")
            print(f"Customer Name :{ result[0]}\nCustomer Account Number :{result[1]}\nCustomer Phone Number :{result[2]}\nCustomer Age :{result[3]}\nCustomer Address :{result[4]}" )
            print("--------x--------")
            flag = False
            return flag
        else:
            print("Account Not Found!")
            print("---------------------x-----------------------")
def pin_check():
    cursor.execute("Select pin from customers where account_number = %s", (acc_number,))
    result = cursor.fetchone()
    return result     
class Create_account:
    def show_credentials(self , cust_name ,cust_phone , cust_age , cust_adress,  cust_pin ):
        print("Account Creation Successfull !")
        print("------->>CUSTOMER ACCOUNT DETAILS<<------")
        print(f"Name : {cust_name}\nPhone Number :{cust_phone}\nYour Age :{cust_age}\nAdress:{cust_adress}")
        print(f"Pin Set Successfullyy ! : {cust_pin}")
    def updation(self ,cust_name,cust_phone , cust_age , cust_adress ,  hide_pin):
        rand_acc = random.randrange(1 , 100000000)
        list = ["A" ,"C" , "D", "O" , "L","Q","Z" , "E" , "S" , "K" , "J" , "P" ]
        rand_pass = random.choice(list)
        rand_key = random.randrange(0,10000000)
        pass_keyy = rand_pass + str(rand_key)
        sql = "Insert into customers (name , account_number,phone_number,age,adress , pin , pass_key) values (%s , %s , %s,%s,%s,%s,%s)"
        values = (cust_name , rand_acc,cust_phone ,cust_age , cust_adress  , hide_pin , pass_keyy)
        cursor.execute(sql , values)
        conn.commit()
        print(f"Your Account Number Is : {rand_acc}")
        print(f"Your Unique Pass Key : {pass_keyy}")
        print("--------------x------------------")
class Pin_change(Customer_details):
    def pin_chng(self):
        try:
            new_pin = int(input("Enter a New  Account pin :"))
            print("")
        except Exception:
            print("Enter only numbers in pin")
        sql = "update customers set pin = %s where account_number = %s"
        values = (new_pin , self.acc_number)
        cursor.execute(sql , values)
        conn.commit()
        print("---->Pin Updated Successfully !!")
        print("------------x---------------")
class Function(Pin_change):
    def function_perform(self , fun):
        print("--------------------------------------------")
        try:
            pin = int(input("Enter Your 4-digit  Account pin :"))
            print("")
        except Exception as v :
            print(v)
        if fun == "check balance":
            a = pin_check()
            if a:
                if a[0] == pin:
                    cursor.execute("select balance from customers where account_number = %s", (self.acc_number,))
                    balance = cursor.fetchone()[0]
                    print(f"---->Current Account Balance Is : {balance}")
                    print("THANK YOU\n ---------------------x----------------------")
                else:
                    print("Entrered Pin Is Wrong !")
                    print("---------------------x-----------------------")
            else:
                print("Account Not Found !")
                print("---------------------x-----------------------")

        elif fun == "withdraw":
            a = pin_check()
            if a:
                if a[0] == pin:
                    withdraw = int(input("Enter amount to withdraw :"))
                    cursor.execute("Select balance from customers where account_number = %s", (self.acc_number,))
                    result2 = cursor.fetchone()
                    if withdraw > result2[0] or withdraw < 0 :
                        print("---->Insufficcient Balance OR Invalid Amount Entered")
                        print("---------------------x-----------------------")
                    else:
                        sql = "update customers set balance = %s where account_number = %s"
                        values= (result2[0] - withdraw , self.acc_number)
                        cursor.execute(sql , values)
                        conn.commit()
                        print("--->Withdraw Successfull !")
                        sql = "insert into transaction_history (account_number , date , transaction) values (%s , %s , %s)"
                        values= (self.acc_number , date.today() ,  -  withdraw)
                        cursor.execute(sql , values)
                        conn.commit()
                        print("THANK YOU\n----------------------------x---------------------------")
                else:
                    print("Entered Pin Is Wrong !")
                    print("---------------------x-----------------------")
            else:
                print("Account Not Found!")
                print("---------------------x-----------------------")

        elif fun == "deposit":
            a = pin_check()
            if a:
                if a[0] == pin:
                    deposit = int(input("Enter amount to deposit:"))
                    cursor.execute("Select balance from customers where account_number = %s", (self.acc_number,))
                    result2 = cursor.fetchone()
                    sql = "update customers set balance = %s where account_number = %s"
                    values= (result2[0] + deposit , self.acc_number)
                    cursor.execute(sql , values)
                    conn.commit()
                    print("---->Deposit Successfull !")
                    sql = "insert into transaction_history (account_number , date , transaction) values (%s , %s , %s)"
                    values= (self.acc_number , date.today() ,  + deposit)
                    cursor.execute(sql , values)
                    conn.commit()
                    print("THANK YOU\n-------------------------x-------------------------")
                else:
                    print("Entered Pin Is wrong !")
                    print("---------------------x-----------------------")
            else:
                print("Account Not Found !")
                print("---------------------x-----------------------")
                    
        elif fun == "transfer money":
            a = pin_check()
            if a:
                    if a[0] == pin:
                        amount_transfer = int(input("Enter amount to Transfer :"))
                        try:
                            trans_acc = int(input("Enter Acccount Number Of Money Reciever :"))
                            print("")
                        except Exception as v :
                            print(v)
                        cursor.execute("Select balance from customers where account_number = %s", (self.acc_number,))
                        result2 = cursor.fetchone()
                        if amount_transfer > result2[0] :
                            print("---->Insufficient Balance")
                            print("---------------------x-----------------------")
                            
                        else:
                            sql = "update customers set balance = %s where account_number = %s"
                            values= (result2[0] - amount_transfer, self.acc_number)
                            cursor.execute(sql , values)
                            conn.commit()
                            print("---->Amount Transferred  Successfully !")
                            print("THANK YOU\n-------------------------x-----------------------------")
                            sql = "insert into transaction_history (account_number , date , transaction) values (%s , %s , %s)"
                            values= (self.acc_number , date.today() ,  - amount_transfer)
                            cursor.execute(sql , values)
                            conn.commit()
                            cursor.execute("Select account_number from customers ")
                            result3 = cursor.fetchall()
                            list = (row[0] for row in result3)
                            if trans_acc in list:
                                cursor.execute("Select balance from customers where account_number = %s", (trans_acc,))
                                result4 = cursor.fetchone()
                                sql = "update customers set balance = %s where account_number = %s"
                                values= (result4[0] + amount_transfer , trans_acc)
                                cursor.execute(sql , values)
                                conn.commit()
                                sql = "insert into transaction_history (account_number , date , transaction) values (%s , %s , %s)"
                                values= (trans_acc , date.today() , +amount_transfer )
                                cursor.execute(sql , values)
                                conn.commit()
           

        elif fun == "check transaction history":
            a = pin_check()
            if a:
                if a[0] == pin:
                    cursor.execute("Select date , transaction from transaction_history where account_number = %s", (self.acc_number,))
                    transactions = cursor.fetchall()
                    if transactions:
                        print("------TRANSACTION HISTORY-------")
                        for i in transactions:
                            transaction_date = i[0]
                            transaction_amount = i[1]
                            print(f"Date : {transaction_date} ------------> Transaction Amount : {transaction_amount}")
                        print("THANK YOU\n----------------------------x----------------------------")
                    else:
                        print("No Transactions Found !")
                        print("---------------------x-----------------------")
                else:
                    print("Entered Pin Is Wrong !")
                    print("---------------------x-----------------------")
            else:
                print("Account Not Found !")
                print("---------------------x-----------------------")
        elif fun == "change details":
            print("-------------------------------------------------")
            a = pin_check()
            if a:
                if a[0] == pin:
                    pass_key = input("Enter Your Unique PassKey :")
                    cursor.execute("Select pass_key from customers where account_number = %s", (self.acc_number,))
                    result = cursor.fetchone()
                    if result[0] == pass_key:
                            print("---> PassKey Matched !")
                            try:
                                phn = int(input("Enter New Phone Number :"))
                                print("")
                            except Exception as v :
                                print(v)
                            if len(str(phn)) >10 or len(str(phn)) < 10:
                                print("Invalid Phone Number Entered\nSTART AGAIN !")
                            else:
                                try:
                                    new_age = int(input("Enter Age:"))
                                    print("")
                                except Exception as v:
                                    print(v)
                                if new_age <18:
                                    print("Invalid age Entered \nSTART AGAIN !")
                                else:
                                    new_adress = input("Enter Your Address:")
                                cursor.execute("Select phone_number , age , adress from customers where account_number = %s", (self.acc_number,))
                                result2 = cursor.fetchone()
                                sql = "update customers set phone_number = %s ,age = %s , adress = %s where account_number = %s"
                                values= (phn,new_age , new_adress , self.acc_number)
                                cursor.execute(sql , values)
                                conn.commit()
                                print("Details Updated Successfullyyyy !")
                                print("---------------------x-----------------------")
                    else:
                        print("You Entered Wrong Pass-Key")
                        print("---------------------x-----------------------")
                else:
                    print("Wrong 4-Digit Pin")
                    print("---------------------x-----------------------")

            else:
                print("Account Not Found !")
                print("---------------------x-----------------------")
        
        else:
            print("No Funstion Found !")
            print("---------------------x-----------------------")


print("--------------------->>>WELCOME<<<---------------------")


panel = input("Enter 'ADMIN' for Admin Panel , Else Please Go Ahead ! :").lower()
if panel == "admin":
    admin_name = input("Enter Admin Name :")
    try:
        id = int(input("Enter Your Admin ID:"))
        admin_pass = int(input("Enter Your Admin Password:"))
        print("")
    except Exception as v :
        print(v)
    admin_acc = admin_function(id , admin_name , admin_pass)
    cursor.execute("Select password from admin where admin_id = %s", (id,))
    result = cursor.fetchone()
    if result:
        if result[0] == admin_pass:
            print("---->Admin Login Successfull !")
            admin_acc.show()
            admin_acc.function_perform(input("Enter Function to perform (Check Customer Details / Delete Account):").lower())
        else:
            print("Admin Password Is Wrong !")
            print("---------------------x-----------------------")
    else:
        print("Admin Account Not Found !")
        print("---------------------x-----------------------")
    
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
else:
    print("--------------------------->>>>WELCOME TO THE BANK<<<<----------------------------")
    create_acc = input("Want To Create Account : enter 'YES' , Else Please Go Ahead ! :").lower()
    if create_acc == "yes":
        cust_name = input("Enter Your Name :")
        try:
            cust_phone = int(input("Enter Phone Number :"))
            print("")
        except Exception as v:
            print(v)
        if len(str(cust_phone)) >10 or len(str(cust_phone)) <10:
            print("Invalid Number Entered")
            print("Start Again !")
            print("-------------------------x----------------------------")
        else:
            try:
                cust_age = int(input("Enter Your Age:"))
                print("")
            except Exception as v:
                print(v)
            if cust_age <18:
                print("Your Are Not Eligible To Open Account !")
                print("--------------------x---------------------")
            else:
                cust_adress = input("Enter Your Adress:")
                try :
                    cust_pin = int(input("Set 4-digit Pin :"))
                except Exception as v :
                    print(v)
                hide_pin = cust_pin
                cust_pin = "****"
                new_acc = Create_account()
                new_acc.show_credentials(cust_name ,cust_phone ,cust_age , cust_adress,  cust_pin)
                new_acc.updation(cust_name, cust_phone , cust_age , cust_adress , hide_pin)
    else:
        name = input("Enter Your name :")
        try:
            acc_number = int(input("Enter Account Number:"))
        except Exception:
            print("Enter only number")
        s = Function (name ,  acc_number)
        a = s.show()
        if a == False:
                pin_change = input("If You Want to change your pin  , Enter 'YES' :").lower()
                if pin_change == "yes":
                    s.pin_chng()
                else:
                    s.function_perform(input("Enter Function to perform (Check Balance/Withdraw/Deposit/Transfer Money/Check Transaction History / Change Details:").lower())
    
        
            