from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="0204",
        database="ntk",
        port=3306
    )

class table1(BaseModel):
    id: int
    username: str
    mobile_number: int
    entry_date: str

@app.get("/")
def index():
    return{"message":"success"}
# table 1

@app.get("/user")
def get_user():
    db=get_db()
    cursor=db.cursor(dictionary=True)

    cursor.execute("select * from user")
    data=cursor.fetchall()

    cursor.close()
    db.close()

    return data

@app.post("/user")
def insert_user(user: table1):
    db=get_db()
    cursor=db.cursor()

    sql="INSERT INTO user (id,username, mobile_number, entry_date) VALUES (%s,%s, %s, %s)"
    cursor.execute(sql,(user.id,user.username,user.mobile_number,user.entry_date))
    db.commit()

    cursor.close()
    db.close()

    return {"message":"success"}

# table2
class table2(BaseModel):
    id: int
    unit: str

@app.get("/unit")
def get_unit():
    db=get_db()
    cursor=db.cursor()
    cursor.execute("select * from unit")
    data=cursor.fetchall()
    cursor.close()
    db.close()
    return data

@app.post("/unit")
def insert_unit(unit: table2):
    db=get_db()
    cursor=db.cursor()

    sql="INSERT INTO unit (id,unit) VALUES (%s,%s)"
    cursor.execute(sql,(unit.id,unit.unit))
    db.commit()

    cursor.close()
    db.close()

    return {"message":"success"}

#table3

class table3(BaseModel):
    id: int
    product_name: str
    unit_id: int
    per_price: int
    expiry_date: str

@app.get("/product")
def get_product():
    db=get_db()
    cursor=db.cursor()

    cursor.execute("select * from product")
    data=cursor.fetchall()

    cursor.close()
    db.close()
    return data

@app.post("/product")
def insert_product(product: table3):
    db=get_db()
    cursor=db.cursor()
    sql="INSERT INTO product(id,product_name, unit_id, per_price, expiry_date) VALUES (%s,%s,%s,%s,%s)"
    cursor.execute(sql,(product.id,product.product_name,product.unit_id,product.per_price,product.expiry_date))
    db.commit()
    cursor.close()
    db.close()
    return {"message":"success"}
#table4

class table4(BaseModel):
    id: int
    user_id: int
    total_amount: int
    order_date: str
    order_states: str

@app.get("/order_list")
def get_order():
    db=get_db()
    cursor=db.cursor()
    cursor.execute("select * from order_list")
    data=cursor.fetchall()
    cursor.close()
    db.close()
    return data

@app.post("/order_list")
def insert_order(order: table4):
    db=get_db()
    cursor=db.cursor()
    sql="INSERT INTO order_list (id,user_id, total_amount, order_date, order_status) VALUES (%s,%s,%s,%s,%s)"
    cursor.execute(sql,(order.id,order.user_id,order.total_amount,order.order_date,order.order_status))
    db.commit()
    cursor.close()
    db.close()
    return {"message":"success"}

#table5

class table5(BaseModel):
    id: int
    order_list_id: int
    product_id: int
    qty: int

@app.get("/order_items")
def get_order_list():
    db=get_db()
    cursor=db.cursor()
    cursor.execute("select * from order_items")
    data=cursor.fetchall()
    cursor.close()
    db.close()
    return data

@app.post("/order_items")
def insert_order(order: table5):
    db=get_db()
    cursor=db.cursor()
    sql="INSERT INTO order_items (id,order_list_id, product_id, qty) VALUES (%s,%s,%s,%s)"
    cursor.execute(sql,(order.id,order.order_list_id,order.product_id,order.qty))
    db.commit()
    cursor.close()
    db.close()
    return {"message":"success"}

@app.get("/full_order_details")
def full_order_details():

    db = get_db()
    cursor = db.cursor(dictionary=True)

    query = """
    SELECT 
        u.id AS user_id,
        u.username,
        u.mobile_number,

        o.id AS order_id,
        o.total_amount,
        o.order_date,
        o.order_status,

        od.qty,

        p.product_name,
        p.per_price,
        p.expiry_date,

        un.unit

    FROM order_items od

    JOIN order_list o 
        ON od.order_list_id = o.id

    JOIN user u 
        ON o.user_id = u.id

    JOIN product p 
        ON od.product_id = p.id

    JOIN unit un 
        ON p.unit_id = un.id
    """

    cursor.execute(query)

    data = cursor.fetchall()

    cursor.close()
    db.close()

    return data

