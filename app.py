from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import pandas as pd
from functools import wraps

app = Flask(__name__)
app.secret_key = "atlas_insights_2024"

# ── Load Data ──────────────────────────────────────────
df = pd.read_csv("data/superstore.csv")
df.columns = df.columns.str.strip()
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=False)
df["Ship Date"]  = pd.to_datetime(df["Ship Date"],  dayfirst=False)
df["Year"]       = df["Order Date"].dt.year
df["Quarter"]    = df["Order Date"].dt.to_period("Q")
df["ShipDays"]   = (df["Ship Date"] - df["Order Date"]).dt.days

INR = 83
def inr(x): return round(x * INR, 2)

# ── Auth ───────────────────────────────────────────────
USERS = {"admin": "atlas2024", "demo": "demo123"}

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("user"):
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

@app.route("/", methods=["GET"])
def root():
    if session.get("user"):
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))

@app.route("/login", methods=["GET","POST"])
def login():
    error = ""
    if request.method == "POST":
        u = request.form.get("username","").strip()
        p = request.form.get("password","").strip()
        if USERS.get(u) == p:
            session["user"] = u
            return redirect(url_for("dashboard"))
        error = "Invalid username or password."
    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ── Pages ──────────────────────────────────────────────
@app.route("/dashboard")
@login_required
def dashboard():
    regions  = sorted(df["Region"].dropna().unique().tolist())
    years    = sorted(df["Year"].dropna().unique().tolist())
    segments = sorted(df["Segment"].dropna().unique().tolist())
    return render_template("index.html", regions=regions, years=years, segments=segments, user=session["user"])

@app.route("/analytics")
@login_required
def analytics():
    categories  = sorted(df["Category"].dropna().unique().tolist())
    subcats     = sorted(df["Sub-Category"].dropna().unique().tolist())
    ship_modes  = sorted(df["Ship Mode"].dropna().unique().tolist())
    regions     = sorted(df["Region"].dropna().unique().tolist())
    states      = sorted(df["State"].dropna().unique().tolist())
    return render_template("analytics.html",
        categories=categories, subcats=subcats,
        ship_modes=ship_modes, regions=regions, states=states,
        user=session["user"])

@app.route("/tips")
@login_required
def tips():
    return render_template("tips.html", user=session["user"])

@app.route("/errors")
@login_required
def errors_page():
    return render_template("errors.html", user=session["user"])

@app.route("/chatbot")
@login_required
def chatbot():
    return render_template("chatbot.html", user=session["user"])

# ── API: Dashboard charts ──────────────────────────────
@app.route("/chart-data")
@login_required
def chart_data():
    region  = request.args.get("region",  "All")
    year    = request.args.get("year",    "All")
    segment = request.args.get("segment", "All")
    f = df.copy()
    if region  != "All": f = f[f["Region"]  == region]
    if year    != "All": f = f[f["Year"]    == int(year)]
    if segment != "All": f = f[f["Segment"] == segment]

    total_sales     = inr(f["Sales"].sum())
    total_profit    = inr(f["Profit"].sum())
    total_orders    = int(f["Order ID"].nunique())
    total_qty       = int(f["Quantity"].sum())
    total_customers = int(f["Customer ID"].nunique())
    avg_discount    = round(f["Discount"].mean() * 100, 1)
    profit_margin   = round(f["Profit"].sum() / f["Sales"].sum() * 100, 1) if f["Sales"].sum() else 0
    loss_orders     = int((f["Profit"] < 0).sum())
    loss_rate       = round(loss_orders / len(f) * 100, 1) if len(f) else 0
    avg_ship_days   = round(f["ShipDays"].mean(), 1)

    cat   = f.groupby("Category")[["Sales","Profit"]].sum().round(2).reset_index()
    q     = f.groupby("Quarter")[["Sales","Profit"]].sum().round(2).reset_index()
    q["Quarter"] = q["Quarter"].astype(str)
    seg   = f.groupby("Segment")["Sales"].sum().round(2).reset_index()
    sub   = f.groupby("Sub-Category")["Profit"].sum().round(2).reset_index().sort_values("Profit", ascending=True)
    ship  = f["Ship Mode"].value_counts().reset_index(); ship.columns=["mode","count"]
    sts   = f.groupby("State")["Sales"].sum().round(2).reset_index().sort_values("Sales",ascending=False).head(8)
    bk    = f.copy(); bk["db"] = (bk["Discount"]*10).round()/10
    disc  = bk.groupby("db")["Profit"].mean().round(2).reset_index()
    mon   = f.groupby(f["Order Date"].dt.strftime("%Y-%m"))["Order ID"].count().reset_index(); mon.columns=["month","count"]
    tc    = f.groupby("Customer Name")["Sales"].sum().round(2).reset_index().sort_values("Sales",ascending=False).head(8)
    reg   = f.groupby("Region")[["Sales","Profit"]].sum().round(2).reset_index()
    worst_sub = sub.iloc[0]["Sub-Category"]; worst_val = inr(sub.iloc[0]["Profit"])

    return jsonify({
        "kpis": {"total_sales":total_sales,"total_profit":total_profit,"total_orders":total_orders,
                 "total_qty":total_qty,"total_customers":total_customers,"avg_discount":avg_discount,
                 "profit_margin":profit_margin,"loss_orders":loss_orders,"loss_rate":loss_rate,"avg_ship_days":avg_ship_days},
        "chart_category":  {"labels":cat["Category"].tolist(),"sales":[inr(v) for v in cat["Sales"]],"profit":[inr(v) for v in cat["Profit"]]},
        "chart_trend":     {"labels":q["Quarter"].tolist(),"sales":[inr(v) for v in q["Sales"]],"profit":[inr(v) for v in q["Profit"]]},
        "chart_segment":   {"labels":seg["Segment"].tolist(),"values":[inr(v) for v in seg["Sales"]]},
        "chart_subcat":    {"labels":sub["Sub-Category"].tolist(),"values":[inr(v) for v in sub["Profit"]]},
        "chart_shipmode":  {"labels":ship["mode"].tolist(),"values":ship["count"].tolist()},
        "chart_states":    {"labels":sts["State"].tolist(),"values":[inr(v) for v in sts["Sales"]]},
        "chart_discount":  {"labels":[f"{int(r*100)}%" for r in disc["db"]],"values":[inr(v) for v in disc["Profit"]]},
        "chart_monthly":   {"labels":mon["month"].tolist(),"values":mon["count"].tolist()},
        "chart_customers": {"labels":tc["Customer Name"].tolist(),"values":[inr(v) for v in tc["Sales"]]},
        "chart_region":    {"labels":reg["Region"].tolist(),"sales":[inr(v) for v in reg["Sales"]],"profit":[inr(v) for v in reg["Profit"]]},
        "insights":        {"worst_sub":worst_sub,"worst_val":worst_val,"loss_rate":loss_rate}
    })

# ── API: Analytics table ───────────────────────────────
@app.route("/analytics-data")
@login_required
def analytics_data():
    category  = request.args.get("category",  "All")
    subcat    = request.args.get("subcat",    "All")
    ship_mode = request.args.get("ship_mode", "All")
    region    = request.args.get("region",    "All")
    state     = request.args.get("state",     "All")
    search    = request.args.get("search",    "").strip().lower()
    page      = int(request.args.get("page", 1))
    per_page  = 20

    f = df.copy()
    if category  != "All": f = f[f["Category"]     == category]
    if subcat    != "All": f = f[f["Sub-Category"]  == subcat]
    if ship_mode != "All": f = f[f["Ship Mode"]     == ship_mode]
    if region    != "All": f = f[f["Region"]        == region]
    if state     != "All": f = f[f["State"]         == state]
    if search:
        mask = (
            f["Order ID"].str.lower().str.contains(search) |
            f["Customer ID"].str.lower().str.contains(search) |
            f["Customer Name"].str.lower().str.contains(search) |
            f["Product Name"].str.lower().str.contains(search) |
            f["City"].str.lower().str.contains(search)
        )
        f = f[mask]

    total = len(f)
    f_page = f.iloc[(page-1)*per_page : page*per_page]

    rows = []
    for _, r in f_page.iterrows():
        rows.append({
            "order_id":     r["Order ID"],
            "order_date":   r["Order Date"].strftime("%d %b %Y"),
            "ship_date":    r["Ship Date"].strftime("%d %b %Y"),
            "ship_days":    int(r["ShipDays"]),
            "ship_mode":    r["Ship Mode"],
            "customer_id":  r["Customer ID"],
            "customer_name":r["Customer Name"],
            "segment":      r["Segment"],
            "city":         r["City"],
            "state":        r["State"],
            "postal_code":  str(r["Postal Code"]),
            "region":       r["Region"],
            "category":     r["Category"],
            "sub_category": r["Sub-Category"],
            "product_name": r["Product Name"],
            "product_id":   r["Product ID"],
            "sales":        inr(r["Sales"]),
            "quantity":     int(r["Quantity"]),
            "discount":     f'{int(r["Discount"]*100)}%',
            "profit":       inr(r["Profit"]),
        })

    # Summary stats for current filter
    stats = {
        "total_rows": total,
        "total_sales": inr(f["Sales"].sum()),
        "total_profit": inr(f["Profit"].sum()),
        "avg_ship_days": round(f["ShipDays"].mean(), 1) if len(f) else 0,
        "loss_count": int((f["Profit"] < 0).sum()),
    }

    return jsonify({"rows": rows, "total": total, "page": page, "per_page": per_page, "stats": stats})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
