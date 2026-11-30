from flask import Flask, render_template, request, redirect, url_for, flash, Response
import sqlite3, os, csv, io
from datetime import date

app = Flask(__name__)
app.secret_key = "procureiq-dev-secret"
DB = os.path.join(os.path.dirname(__file__), "procureiq.db")

def connect():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row
    c.execute("PRAGMA foreign_keys=ON")
    return c

def init_db():
    c=connect()
    c.executescript("""
    CREATE TABLE IF NOT EXISTS suppliers(id INTEGER PRIMARY KEY, name TEXT NOT NULL, contact TEXT, email TEXT, phone TEXT, address TEXT);
    CREATE TABLE IF NOT EXISTS materials(id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL, name TEXT NOT NULL, unit TEXT DEFAULT 'pcs', stock INTEGER DEFAULT 0, reorder INTEGER DEFAULT 10, cost REAL DEFAULT 0);
    CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, po TEXT UNIQUE NOT NULL, supplier_id INTEGER NOT NULL, material_id INTEGER NOT NULL, qty INTEGER NOT NULL, ordered TEXT NOT NULL, due TEXT NOT NULL, status TEXT DEFAULT 'Open', FOREIGN KEY(supplier_id) REFERENCES suppliers(id), FOREIGN KEY(material_id) REFERENCES materials(id));
    CREATE TABLE IF NOT EXISTS receipts(id INTEGER PRIMARY KEY, order_id INTEGER NOT NULL, received TEXT NOT NULL, qty INTEGER NOT NULL, accepted INTEGER NOT NULL, rejected INTEGER NOT NULL, notes TEXT, FOREIGN KEY(order_id) REFERENCES orders(id));
    CREATE TABLE IF NOT EXISTS demand(id INTEGER PRIMARY KEY, material_id INTEGER NOT NULL, qty INTEGER NOT NULL, due TEXT NOT NULL, purpose TEXT, FOREIGN KEY(material_id) REFERENCES materials(id));
    """)
    if c.execute("SELECT COUNT(*) FROM suppliers").fetchone()[0]==0:
        c.executemany("INSERT INTO suppliers(name,contact,email,phone,address) VALUES(?,?,?,?,?)",[
        ("Apex Industrial Supplies","R. Mehta","sales@apex.example","9876501234","Pune"),
        ("Metro Components","S. Patil","orders@metro.example","9876505678","Nashik")])
        c.executemany("INSERT INTO materials(code,name,unit,stock,reorder,cost) VALUES(?,?,?,?,?,?)",[
        ("MAT-001","Steel Sheet","kg",75,100,82.5),("MAT-002","Copper Wire","m",520,200,34),("MAT-003","Industrial Bolts","pcs",320,500,4.5)])
        c.execute("INSERT INTO orders(po,supplier_id,material_id,qty,ordered,due,status) VALUES(?,?,?,?,?,?,?)",("PO-1001",1,1,200,"2026-11-10","2026-11-25","Open"))
        c.execute("INSERT INTO receipts(order_id,received,qty,accepted,rejected,notes) VALUES(?,?,?,?,?,?)",(1,"2026-11-27",80,75,5,"Sample partial receipt"))
        c.execute("INSERT INTO demand(material_id,qty,due,purpose) VALUES(?,?,?,?)",(1,120,"2026-12-05","Production batch A"))
    c.commit(); c.close()

@app.context_processor
def common():
    return {"today":date.today().isoformat()}

@app.route("/")
def home():
    c=connect()
    k={"suppliers":c.execute("SELECT COUNT(*) FROM suppliers").fetchone()[0],
       "orders":c.execute("SELECT COUNT(*) FROM orders").fetchone()[0],
       "materials":c.execute("SELECT COUNT(*) FROM materials").fetchone()[0],
       "value":c.execute("SELECT COALESCE(SUM(stock*cost),0) FROM materials").fetchone()[0]}
    low=c.execute("SELECT * FROM materials WHERE stock<=reorder ORDER BY stock").fetchall()
    late=c.execute("""SELECT o.*,s.name supplier,m.name material,COALESCE(SUM(r.qty),0) received
      FROM orders o JOIN suppliers s ON s.id=o.supplier_id JOIN materials m ON m.id=o.material_id
      LEFT JOIN receipts r ON r.order_id=o.id WHERE o.due<? AND o.status!='Closed'
      GROUP BY o.id HAVING received<o.qty""",(date.today().isoformat(),)).fetchall()
    c.close(); return render_template("home.html",k=k,low=low,late=late)

@app.route("/suppliers",methods=["GET","POST"])
def suppliers():
    c=connect()
    if request.method=="POST":
        c.execute("INSERT INTO suppliers(name,contact,email,phone,address) VALUES(?,?,?,?,?)",
        tuple(request.form.get(x,"") for x in ["name","contact","email","phone","address"]))
        c.commit(); c.close(); flash("Supplier added."); return redirect(url_for("suppliers"))
    rows=c.execute("SELECT * FROM suppliers ORDER BY name").fetchall(); c.close()
    return render_template("suppliers.html",rows=rows)

@app.route("/materials",methods=["GET","POST"])
def materials():
    c=connect()
    if request.method=="POST":
        try:
            c.execute("INSERT INTO materials(code,name,unit,stock,reorder,cost) VALUES(?,?,?,?,?,?)",
            (request.form["code"],request.form["name"],request.form["unit"],int(request.form["stock"]),int(request.form["reorder"]),float(request.form["cost"])))
            c.commit(); flash("Material added.")
        except sqlite3.IntegrityError: flash("That material code already exists.")
        c.close(); return redirect(url_for("materials"))
    rows=c.execute("SELECT * FROM materials ORDER BY name").fetchall(); c.close()
    return render_template("materials.html",rows=rows)

@app.route("/orders",methods=["GET","POST"])
def orders():
    c=connect()
    if request.method=="POST":
        c.execute("INSERT INTO orders(po,supplier_id,material_id,qty,ordered,due,status) VALUES(?,?,?,?,?,?,?)",
        (request.form["po"],request.form["supplier_id"],request.form["material_id"],int(request.form["qty"]),request.form["ordered"],request.form["due"],request.form["status"]))
        c.commit(); c.close(); flash("Purchase order created."); return redirect(url_for("orders"))
    suppliers=c.execute("SELECT * FROM suppliers").fetchall(); materials=c.execute("SELECT * FROM materials").fetchall()
    rows=c.execute("""SELECT o.*,s.name supplier,m.name material,COALESCE(SUM(r.qty),0) received,
      COALESCE(SUM(r.accepted),0) accepted,COALESCE(SUM(r.rejected),0) rejected
      FROM orders o JOIN suppliers s ON s.id=o.supplier_id JOIN materials m ON m.id=o.material_id
      LEFT JOIN receipts r ON r.order_id=o.id GROUP BY o.id ORDER BY o.id DESC""").fetchall()
    c.close(); return render_template("orders.html",rows=rows,suppliers=suppliers,materials=materials)

@app.route("/receipts",methods=["GET","POST"])
def receipts():
    c=connect()
    if request.method=="POST":
        q=int(request.form["qty"]); a=int(request.form["accepted"]); r=int(request.form["rejected"])
        if min(q,a,r)<0 or a+r!=q: flash("Accepted + rejected quantities must equal total received.")
        else:
            oid=int(request.form["order_id"])
            order=c.execute("SELECT material_id,qty FROM orders WHERE id=?",(oid,)).fetchone()
            if order:
                c.execute("INSERT INTO receipts(order_id,received,qty,accepted,rejected,notes) VALUES(?,?,?,?,?,?)",
                (oid,request.form["received"],q,a,r,request.form.get("notes","")))
                c.execute("UPDATE materials SET stock=stock+? WHERE id=?",(a,order["material_id"]))
                total=c.execute("SELECT SUM(qty) FROM receipts WHERE order_id=?",(oid,)).fetchone()[0]
                if total>=order["qty"]: c.execute("UPDATE orders SET status='Closed' WHERE id=?",(oid,))
                c.commit(); flash("Receipt recorded; accepted units added to stock.")
        c.close(); return redirect(url_for("receipts"))
    orders=c.execute("SELECT o.*,s.name supplier,m.name material FROM orders o JOIN suppliers s ON s.id=o.supplier_id JOIN materials m ON m.id=o.material_id ORDER BY o.id DESC").fetchall()
    rows=c.execute("SELECT r.*,o.po,s.name supplier,m.name material FROM receipts r JOIN orders o ON o.id=r.order_id JOIN suppliers s ON s.id=o.supplier_id JOIN materials m ON m.id=o.material_id ORDER BY r.id DESC").fetchall()
    c.close(); return render_template("receipts.html",orders=orders,rows=rows)

@app.route("/demand",methods=["GET","POST"])
def demand():
    c=connect()
    if request.method=="POST":
        c.execute("INSERT INTO demand(material_id,qty,due,purpose) VALUES(?,?,?,?)",(request.form["material_id"],int(request.form["qty"]),request.form["due"],request.form.get("purpose","")))
        c.commit(); c.close(); flash("Production demand saved."); return redirect(url_for("demand"))
    mats=c.execute("SELECT * FROM materials").fetchall()
    rows=c.execute("SELECT d.*,m.name material,m.code FROM demand d JOIN materials m ON m.id=d.material_id ORDER BY d.due").fetchall()
    c.close(); return render_template("demand.html",mats=mats,rows=rows)

@app.route("/analytics")
def analytics():
    c=connect()
    suppliers=c.execute("SELECT * FROM suppliers ORDER BY name").fetchall()
    score=[]
    for s in suppliers:
        rs=c.execute("""SELECT r.*,o.due FROM receipts r JOIN orders o ON o.id=r.order_id WHERE o.supplier_id=?""",(s["id"],)).fetchall()
        received=sum(x["qty"] for x in rs); accepted=sum(x["accepted"] for x in rs); rejected=sum(x["rejected"] for x in rs)
        ontime=sum(x["qty"] for x in rs if x["received"]<=x["due"])
        delivery=ontime/received*100 if received else 0
        reject=rejected/received*100 if received else 0
        score.append({"name":s["name"],"receipts":len(rs),"delivery":round(delivery,1),"reject":round(reject,1),"score":round(.7*delivery+.3*(100-reject)) if received else 0})
    inventory=c.execute("""SELECT m.*,(SELECT COALESCE(SUM(qty),0) FROM demand d WHERE d.material_id=m.id AND d.due>=?) demand
       FROM materials m ORDER BY m.name""",(date.today().isoformat(),)).fetchall()
    c.close()
    return render_template("analytics.html",score=score,inventory=inventory)

@app.route("/export/<kind>")
def export(kind):
    c=connect(); out=io.StringIO(); w=csv.writer(out)
    if kind=="suppliers":
        w.writerow(["ID","Name","Contact","Email","Phone","Address"]); rows=c.execute("SELECT * FROM suppliers").fetchall()
        for x in rows:w.writerow(list(x))
    elif kind=="inventory":
        w.writerow(["Code","Material","Unit","Stock","Reorder","Unit cost"]); rows=c.execute("SELECT * FROM materials").fetchall()
        for x in rows:w.writerow(list(x)[1:])
    else:
        w.writerow(["PO","Supplier","Material","Quantity","Order date","Due date","Status"])
        rows=c.execute("SELECT o.po,s.name,m.name,o.qty,o.ordered,o.due,o.status FROM orders o JOIN suppliers s ON s.id=o.supplier_id JOIN materials m ON m.id=o.material_id").fetchall()
        for x in rows:w.writerow(list(x))
    c.close(); return Response("\\ufeff"+out.getvalue(),mimetype="text/csv",headers={"Content-Disposition":f"attachment; filename={kind}.csv"})

init_db()

if __name__ == "__main__":
    app.run(debug=False)
