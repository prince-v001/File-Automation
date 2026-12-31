import mysql.connector
import streamlit as st
from datetime import date
import random
conn = mysql.connector.connect(host = "localhost" , user = "root" , password = "root" , database = "bank")
cursor = conn.cursor()

st.title("Welcome To Our Bank !")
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
                st.subheader("ADMIN DETAILS")
                st.write(f"Admin ID :{ result[0]}\nAdmin Name :{result[1]}" )
                print("--------x--------")
                flag = False
                return flag
            else:
                st.error("Admin Account Not Found!")
                print("---------------------x-----------------------")
class admin_function(Admin_details):
    def function_perform(self , fun):
        if fun == "check customer details":
            # print("---------------------------------------------")
            try:
                acc_number = st.number_input("Enter Customer Account Number :")
                print("")
            except Exception as v :
                print(v)
            cursor.execute("select name , account_number , phone_number , age , adress  from customers where account_number = %s", (acc_number,))
            result = cursor.fetchone()
            if result:
                st.subheader("CUSTOMER ACCOUNT DETAILS")
                st.write(f"Customer Name :{ result[0]}\nCustomer Account Number :{result[1]}\nCustomer Phone Number :{result[2]}\nCustomer Age :{result[3]}\nCustomer Address :{result[4]}" )
                # print("--------x--------")
            else:
                st.error("Account Not Found!")
                # print("---------------------x-----------------------")
        elif fun == "delete account":
            # print("------------------------------------------")
            try:
                acc_number = st.number_input("Enter Customer Account Number :")
                print("")
            except Exception as v :
                print(v)
            cursor.execute("select account_number , pass_key from customers where account_number = %s", (acc_number,))
            result = cursor.fetchone()
            if result:
                if result[0] == acc_number:
                    unique_pass = st.number_input("Enter Customer's Unique PassKey :")
                    if result[1] == unique_pass:
                        cursor.execute("select name , account_number , phone_number , age , adress  from customers where pass_key = %s", (unique_pass,))
                        result1 = cursor.fetchone()
                        st.subheader("ACCOUNT TO BE DELETED")
                        st.write(f"Customer Name :{ result1[0]}\nCustomer Account Number :{result1[1]}\nCustomer Phone Number :{result1[2]}\nCustomer Age :{result1[3]}\nCustomer Address :{result1[4]}" )
                        assurance = st.selectbox("Confirmation" , ["Yes" , "No"])
                        if assurance == "Yes":
                            sql = "delete from customers where pass_key = %s"
                            values = (unique_pass,)
                            cursor.execute(sql , values)
                            conn.commit()
                            st.success("Account Deleted Successfully !")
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
            st.subheader("CUSTOMER ACCOUNT DETAILS")
            st.write(f"Customer Name :{ result[0]}")
            st.write(f"Customer Account Number :{result[1]}")
            st.write(f"Customer Phone Number :{result[2]}")
            st.write(f"Customer Age :{result[3]}")
            st.write(f"Customer Address :{result[4]}" )
            # print("--------x--------")
            flag = False
            return flag
        elif result == False:
            st.error("Account Not Found!")
            # print("---------------------x-----------------------")
def pin_check():
    cursor.execute("Select pin from customers where account_number = %s", (acc_number,))
    result = cursor.fetchone()
    return result     
class Create_account:
    def show_credentials(self , cust_name ,cust_phone , cust_age , cust_adress,  cust_pin ):
        st.success("Account Creation Successfull !")
        st.subheader("CUSTOMER ACCOUNT DETAILS")
        st.write(f"Name : {cust_name}")
        st.write(f"Phone Number :{cust_phone}")
        st.write(f"Your Age :{cust_age}")
        st.write(f"Adress:{cust_adress}")
        st.write(f"Pin Set Successfullyy ! : {cust_pin}")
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
        st.write(f"Your Account Number Is : {rand_acc}")
        st.write(f"Your Unique Pass Key : {pass_keyy}")
        # print("--------------x------------------")
class Pin_change(Customer_details):
    def pin_chng(self):
        # try:
        new_pin = st.number_input("Enter a New  Account pin :")
        #     print("")
        # except Exception:
        #     print("Enter only numbers in pin")
        sql = "update customers set pin = %s where account_number = %s"
        values = (new_pin , self.acc_number)
        cursor.execute(sql , values)
        conn.commit()
        if st.button("Submit"):
            st.success("Pin Updated Successfully !!")
        # print("------------x---------------")
class Function(Pin_change):
    def function_perform(self , fun):
        # print("--------------------------------------------")
        # try:
        pin = st.number_input("Enter Your 4-digit  Account pin :")
            # print("")
        # except Exception as v :
            # print(v)
        if fun == "Check Balance":
            a = pin_check()
            if a:
                if a[0] == pin:
                    cursor.execute("select balance from customers where account_number = %s", (self.acc_number,))
                    balance = cursor.fetchone()[0]
                    st.write(f"---->Current Account Balance Is : {balance}")
                    # print("THANK YOU\n ---------------------x----------------------")
                else:
                    print("Entrered Pin Is Wrong !")
                    # print("---------------------x-----------------------")
            elif a == False:
                st.error("Account Not Found !")
                # print("---------------------x-----------------------")

        elif fun == "Withdraw":
            a = pin_check()
            if a:
                if a[0] == pin:
                    withdraw = st.number_input("Enter amount to withdraw :")
                    if st.button("Submit"):
                        cursor.execute("Select balance from customers where account_number = %s", (self.acc_number,))
                        result2 = cursor.fetchone()
                        if withdraw > result2[0] or withdraw < 0 :
                            st.error("---->Insufficient Balance OR Invalid Amount Entered")
                            # print("---------------------x-----------------------")
                        elif withdraw < result2[0] and withdraw > 0:

                            sql = "update customers set balance = %s where account_number = %s"
                            values= (result2[0] - withdraw , self.acc_number)
                            cursor.execute(sql , values)
                            conn.commit()
                            # print("--->Withdraw Successfull !")
                            sql = "insert into transaction_history (account_number , date , transaction) values (%s , %s , %s)"
                            values= (self.acc_number , date.today() ,  -  withdraw)
                            cursor.execute(sql , values)
                            conn.commit()
                            st.success("Amount Withdraw Succesfull !")
                        # print("THANK YOU\n----------------------------x---------------------------")
                else:
                    st.error("Entered Pin Is Wrong !")
                    print("---------------------x-----------------------")
            elif a == False:
                st.error("Account Not Found!")
                # print("---------------------x-----------------------")

        elif fun == "Deposit":
            a = pin_check()
            if a:
                if a[0] == pin:
                    deposit = st.number_input("Enter amount to deposit:")
                    cursor.execute("Select balance from customers where account_number = %s", (self.acc_number,))
                    result2 = cursor.fetchone()
                    sql = "update customers set balance = %s where account_number = %s"
                    values= (result2[0] + deposit , self.acc_number)
                    cursor.execute(sql , values)
                    conn.commit()
                    sql = "insert into transaction_history (account_number , date , transaction) values (%s , %s , %s)"
                    values= (self.acc_number , date.today() ,  + deposit)
                    cursor.execute(sql , values)
                    conn.commit()
                    if st.button("Submit"):
                        st.success("Amount Deposited Successfully !")
                    # print("THANK YOU\)
                else:
                    st.error("Entered Pin Is wrong !")
                    # print("---------------------x-----------------------")
            elif a == False:
                st.error("Account Not Found !")
                # print("---------------------x-----------------------")
                    
        elif fun == "Transfer Money":
            a = pin_check()
            if a:
                    if a[0] == pin:
                        amount_transfer = st.number_input("Enter amount to Transfer :")
                        # try:
                        trans_acc = st.number_input("Enter Acccount Number Of Money Reciever :")
                                # print("")
                            # except Exception as v :
                            #     print(v)
                        if st.button("Submit"):    
                            cursor.execute("Select balance from customers where account_number = %s", (self.acc_number,))
                            result2 = cursor.fetchone()
                            if amount_transfer > result2[0] :
                                st.error("Insufficient Balance")
                                # print("---------------------x-----------------------")
                                
                            elif amount_transfer <= result2[0]:
                                sql = "update customers set balance = %s where account_number = %s"
                                values= (result2[0] - amount_transfer, self.acc_number)
                                cursor.execute(sql , values)
                                conn.commit()
                                st.success("Amount Transferred  Successfully !")
                                # print("THANK YOU\n-------------------------x-----------------------------")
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
                    else:
                        st.error("Entered Pin Is Wrong !")
                        # print("---------------------x-----------------------")
           

        elif fun == "Check Transaction History":
            a = pin_check()
            if a:
                if a[0] == pin:
                    cursor.execute("Select date , transaction from transaction_history where account_number = %s", (self.acc_number,))
                    transactions = cursor.fetchall()
                    if transactions:
                        st.subheader("TRANSACTION HISTORY")
                        for i in transactions:
                            transaction_date = i[0]
                            transaction_amount = i[1]
                            st.write(f"Date : {transaction_date}")
                            st.write(f"Transaction Amount : {transaction_amount}")
                    elif transactions == False:
                        st.error("No Transactions Found !")
                        # st.write("---------------------x-----------------------")
                else:
                    st.error("Entered Pin Is Wrong !")
                    # print("---------------------x-----------------------")
            elif a == False:
                st.error("Account Not Found !")
                # print("---------------------x-----------------------")
        elif fun == "Change Details":
            # print("-------------------------------------------------")
            a = pin_check()
            if a:
                if a[0] == pin:
                    pass_key = st.text_input("Enter Your Unique PassKey :")
                    if st.button("Submit"):
                        cursor.execute("Select pass_key from customers where account_number = %s", (self.acc_number,))
                        result = cursor.fetchone()
                        if result[0] == pass_key:
                                st.success("PassKey Matched !")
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


# print("--------------------->>>WELCOME<<<---------------------")


panel = st.selectbox("Go Ahead As " , ["Admin" , "Customer"])
if panel == "Admin":
    admin_name = st.text_input("Enter Admin Name :")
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
    # print("--------------------------->>>>WELCOME TO THE BANK<<<<----------------------------")
    create_acc = st.text_input("Want To Create Account : enter 'YES' , Else Please Go Ahead ! :").lower()
    if create_acc == "yes":
        cust_name = st.text_input("Enter Your Name :")
        try:
            cust_phone = st.number_input("Enter Phone Number :" , placeholder = "Enter 10-digit Phone Number" , max_chars = 10)
            print("")
        except Exception as v:
            print(v)
        # if len(str(cust_phone)) >10 or len(str(cust_phone)) <10:
        #     st.warning("Invalid Number Entered")
        #     st.error("Start Again !")
            # print("-------------------------x----------------------------")
        else:
            try:
                cust_age = st.number_input("Enter Your Age:" , placeholder = "" , max_chars = 2)
                print("")
            except Exception as v:
                print(v)
            if cust_age <18 or cust_age ==0:
                st.error("Your Are Not Eligible To Open Account !")
                # print("--------------------x---------------------")
            else:
                cust_adress = st.text_input("Enter Your Adress:")
                try :
                    cust_pin = st.number_input("Set 4-digit Pin :")
                except Exception as v :
                    print(v)
                hide_pin = cust_pin
                cust_pin = "****"
                if st.button("Sbmit"):
                    new_acc = Create_account()
                    new_acc.show_credentials(cust_name ,cust_phone ,cust_age , cust_adress,  cust_pin)
                    new_acc.updation(cust_name, cust_phone , cust_age , cust_adress , hide_pin)
    elif create_acc == "no":
        name = st.text_input("Enter Your name :")
        # try:
        acc_number = st.number_input("Enter Account Number:")
        # except Exception:
        #     print("Enter only number")
        s = Function (name ,  acc_number)
        a = s.show()
        if a == False:
                pin_change = st.text_input("If You Want to change your pin  , Enter 'YES' :").lower()
                if pin_change == "yes":
                    s.pin_chng()
                else:
                    s.function_perform(st.selectbox("Select Function to perform" , ["Check Balance","Withdraw","Deposit","Transfer Money","Check Transaction History","Change Details:"]))
    
        
            