import telebot, json, os, time
from telebot import types

# ============ SETTING ============
TOKEN = "9033122076:AAFx6-hlq-XDS6Ndm_z3i0kI_PrXI0oli0I"
ADMIN_ID = 8841746353  # @userinfobot se le
ADMIN_USERNAME = "@tgknowN4X"
UPI_ID = "8011439208@pthdfc"
BOT_NAME = "N4X STORE BOT"

bot = telebot.TeleBot(TOKEN)
DB = "database.json"

def load_db():
    if os.path.exists(DB):
        with open(DB,"r") as f: return json.load(f)
    return {"products": {
        "p1":{"cat":"FF ID","name":"🔥 FF NORMAL ID","price":199,"desc":"✅ Level 50+\n✅ Old Bundles\n✅ Linked: Google","photo":"","stock":"Available ✅"},
        "p2":{"cat":"FF ID","name":"💎 FF EVO MAX ID","price":999,"desc":"✅ All Evo Max\n✅ Rare Bundles\n✅ 500+ Emotes","photo":"","stock":"Available ✅"},
        "p3":{"cat":"FF ID","name":"👑 FF VIP COLLECTION ID","price":1999,"desc":"✅ Full Collection\n✅ All Gun Skin Max","photo":"","stock":"Available ✅"},
        "p4":{"cat":"Glory","name":"🏆 1 LAKH GLORY","price":99,"desc":"⚡ 1 Hour Delivery\n✅ Safe Method","photo":"","stock":"Available ✅"},
        "p5":{"cat":"Glory","name":"💥 5 LAKH GLORY","price":299,"desc":"⚡ Fast Delivery\n✅ 100% Safe","photo":"","stock":"Available ✅"},
        "p6":{"cat":"Glory","name":"👑 FULL GLORY","price":499,"desc":"⚡ 1 Day Delivery\n✅ Guild Top 1","photo":"","stock":"Available ✅"},
        "p7":{"cat":"Service","name":"💎 DIAMOND TOPUP","price":80,"desc":"✅ 100 Diamond - ₹80\n✅ Instant","photo":"","stock":"Available ✅"},
        "p8":{"cat":"Service","name":"🎮 CUSTOM ROOM","price":49,"desc":"✅ Full Custom\n✅ Live Support","photo":"","stock":"Available ✅"},
    }, "orders":[]}

def save_db():
    with open(DB,"w") as f: json.dump(db,f,indent=2)

db = load_db()
products = db["products"]
state = {}  # Admin/User state

# ============ BUTTONS ============
def main_menu():
    mk = types.InlineKeyboardMarkup(row_width=2)
    mk.add(
        types.InlineKeyboardButton("🔥 FF ID SHOP", callback_data="cat_FF ID"),
        types.InlineKeyboardButton("🏆 GUILD GLORY", callback_data="cat_Glory"),
        types.InlineKeyboardButton("💎 ALL SERVICE", callback_data="cat_Service"),
        types.InlineKeyboardButton("🛍️ ALL PRODUCTS", callback_data="cat_ALL"),
        types.InlineKeyboardButton("📦 MY ORDERS", callback_data="my_orders"),
        types.InlineKeyboardButton("📞 SUPPORT", url=f"https://t.me/{ADMIN_USERNAME}"),
        types.InlineKeyboardButton("⭐ REVIEWS", callback_data="reviews"),
        types.InlineKeyboardButton("❓ HOW TO BUY?", callback_data="how"),
    )
    return mk

def back_home():
    mk = types.InlineKeyboardMarkup()
    mk.add(types.InlineKeyboardButton("🏠 HOME", callback_data="home"))
    return mk

# ============ START ============
@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id,
        f"✨ **Welcome {m.from_user.first_name}** ✨\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"👑 **{BOT_NAME}** 👑\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"🔥 FF ID Selling\n"
        f"🏆 Guild Glory Bot\n"
        f"💎 Diamond / Custom / All Service\n"
        f"⚡ Fast Delivery | ✅ Trusted\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"👇 **Neeche se Select Karo:**",
        reply_markup=main_menu(), parse_mode="Markdown")

@bot.callback_query_handler(func=lambda c: c.data=="home")
def home(c):
    bot.edit_message_text("🏠 **HOME MENU**\n\n👇 Select Karo:", c.message.chat.id, c.message.message_id, reply_markup=main_menu())

@bot.callback_query_handler(func=lambda c: c.data=="how")
def how(c):
    mk = types.InlineKeyboardMarkup()
    mk.add(types.InlineKeyboardButton("🛒 SHOP KARO", callback_data="home"))
    mk.add(types.InlineKeyboardButton("🔙 BACK", callback_data="home"))
    bot.edit_message_text("❓ **HOW TO BUY?**\n\n1️⃣ Product Select Karo\n2️⃣ BUY NOW dabao\n3️⃣ UPI pe Payment Karo\n4️⃣ Screenshot Admin ko bhejo\n5️⃣ 10 Min me Delivery ✅", c.message.chat.id, c.message.message_id, reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data=="reviews")
def rev(c):
    mk = back_home()
    bot.edit_message_text("⭐ **REVIEWS**\n\n⭐⭐⭐⭐⭐ - Rohit: Bhai trusted hai, ID mil gayi\n⭐⭐⭐⭐⭐ - Aman: Glory 1 ghante me ho gaya\n⭐⭐⭐⭐⭐ - Priya: Fast delivery, thank you", c.message.chat.id, c.message.message_id, reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data=="my_orders")
def myord(c):
    mk = back_home()
    my = [o for o in db["orders"] if o["user_id"]==c.from_user.id]
    if not my:
        bot.edit_message_text("📦 **MY ORDERS**\n\nAbhi koi order nahi hai.", c.message.chat.id, c.message.message_id, reply_markup=mk)
        return
    txt="📦 **MY ORDERS:**\n\n"
    for o in my[-5:]:
        txt+=f"{o['product']} - ₹{o['price']} - {o['status']}\n"
    bot.edit_message_text(txt, c.message.chat.id, c.message.message_id, reply_markup=mk)

# ============ SHOP - BUTTON WALA ============
@bot.callback_query_handler(func=lambda c: c.data.startswith("cat_"))
def show_cat(c):
    cat = c.data.replace("cat_","")
    mk = types.InlineKeyboardMarkup(row_width=1)
    for pid,p in products.items():
        if cat=="ALL" or p["cat"]==cat:
            mk.add(types.InlineKeyboardButton(f"{p['name']} | ₹{p['price']} 💰", callback_data=f"view_{pid}"))
    mk.add(types.InlineKeyboardButton("🔙 BACK", callback_data="home"))
    mk.add(types.InlineKeyboardButton("🏠 HOME", callback_data="home"))
    bot.edit_message_text(f"🛍️ **{cat} COLLECTION**\n\n👇 Product Select Karo:", c.message.chat.id, c.message.message_id, reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("view_"))
def view(c):
    pid=c.data.replace("view_","")
    p=products[pid]
    mk=types.InlineKeyboardMarkup(row_width=2)
    mk.add(
        types.InlineKeyboardButton(f"💳 BUY NOW - ₹{p['price']}", callback_data=f"buy_{pid}"),
        types.InlineKeyboardButton("📞 ASK ADMIN", url=f"https://t.me/{ADMIN_USERNAME}"),
        types.InlineKeyboardButton("🔙 BACK", callback_data=f"cat_{p['cat']}"),
        types.InlineKeyboardButton("🏠 HOME", callback_data="home"),
    )
    txt=f"✨ **{p['name']}**\n━━━━━━━━━━━━━━━\n{p['desc']}\n━━━━━━━━━━━━━━━\n💰 Price: **₹{p['price']}**\n📦 Stock: **{p['stock']}**\n⚡ Delivery: **10 Min**\n🛡️ Warranty: **Full**"
    bot.edit_message_text(txt, c.message.chat.id, c.message.message_id, reply_markup=mk, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda c: c.data.startswith("buy_"))
def buy(c):
    pid=c.data.replace("buy_","")
    p=products[pid]
    # Order Save
    db["orders"].append({"user_id":c.from_user.id,"username":c.from_user.username,"product":p["name"],"price":p["price"],"status":"Pending ⏳","time":time.strftime("%d-%m %H:%M")})
    save_db()
    mk=types.InlineKeyboardMarkup()
    mk.add(types.InlineKeyboardButton("📤 SCREENSHOT BHEJO", url=f"https://t.me/{ADMIN_USERNAME}"))
    mk.add(types.InlineKeyboardButton("🏠 HOME", callback_data="home"))
    bot.send_message(c.message.chat.id, f"🧾 **ORDER CONFIRMED**\n━━━━━━━━━━━━━━━\n{p['name']}\n💰 Pay: **₹{p['price']}**\n💳 UPI: `{UPI_ID}`\n━━━━━━━━━━━━━━━\n1️⃣ UPI pe Pay Karo\n2️⃣ Screenshot Bhejo\n3️⃣ 10 Min me Delivery ✅", reply_markup=mk, parse_mode="Markdown")
    bot.send_message(ADMIN_ID, f"🔔 **NEW ORDER!**\n\n👤 User: @{c.from_user.username} | ID: {c.from_user.id}\n📦 Product: {p['name']}\n💰 Price: ₹{p['price']}\n⏰ Time: {time.strftime('%d-%m %H:%M')}")

# ============ ADMIN PANEL - FULL BUTTON ============
@bot.message_handler(commands=['admin'])
def admin(m):
    if m.from_user.id != ADMIN_ID:
        bot.reply_to(m,"❌ Tu Admin Nahi Hai!"); return
    mk=types.InlineKeyboardMarkup(row_width=2)
    mk.add(
        types.InlineKeyboardButton("➕ ADD PRODUCT", callback_data="ad_add"),
        types.InlineKeyboardButton("✏️ EDIT PRICE", callback_data="ad_price"),
        types.InlineKeyboardButton("📝 EDIT NAME", callback_data="ad_name"),
        types.InlineKeyboardButton("📄 EDIT DESC", callback_data="ad_desc"),
        types.InlineKeyboardButton("🗑️ DELETE PRODUCT", callback_data="ad_del"),
        types.InlineKeyboardButton("📦 ALL PRODUCTS", callback_data="ad_list"),
        types.InlineKeyboardButton("📋 ALL ORDERS", callback_data="ad_orders"),
        types.InlineKeyboardButton("📢 BROADCAST", callback_data="ad_bc"),
        types.InlineKeyboardButton("📊 STATS", callback_data="ad_stats"),
        types.InlineKeyboardButton("💳 CHANGE UPI", callback_data="ad_upi"),
    )
    bot.send_message(m.chat.id, "👑 **ADVANCE ADMIN PANEL**\n\nSab Button Se Hoga:", reply_markup=mk)

@bot.callback_query_handler(func=lambda c: c.data.startswith("ad_"))
def admin_cb(c):
    if c.from_user.id != ADMIN_ID: return
    act=c.data

    if act=="ad_list":
        txt="📦 **ALL PRODUCTS:**\n\n"
        for pid,p in products.items():
            txt+=f"`{pid}` | {p['name']} | ₹{p['price']} | {p['cat']}\n"
        bot.send_message(c.message.chat.id, txt, parse_mode="Markdown")

    if act=="ad_stats":
        total=sum(o["price"] for o in db["orders"])
        bot.send_message(c.message.chat.id, f"📊 **STATS**\n\n📦 Total Products: {len(products)}\n🛒 Total Orders: {len(db['orders'])}\n💰 Total Sale: ₹{total}")

    if act=="ad_orders":
        txt="📋 **LAST 10 ORDERS:**\n\n"
        for o in db["orders"][-10:]:
            txt+=f"@{o['username']} - {o['product']} - ₹{o['price']} - {o['status']}\n"
        bot.send_message(c.message.chat.id, txt or "No Orders")

    if act=="ad_add":
        state[c.from_user.id]="add_name"
        bot.send_message(c.message.chat.id, "➕ **ADD PRODUCT - STEP 1/4**\n\nProduct ka **NAAM** bhejo\nEx: 🔥 FF NEW ID")

    if act in ["ad_price","ad_name","ad_desc","ad_del"]:
        mk=types.InlineKeyboardMarkup()
        for pid,p in products.items():
            mk.add(types.InlineKeyboardButton(f"{p['name']} - ₹{p['price']}", callback_data=f"{act}_{pid}"))
        label={"ad_price":"✏️ Kiska PRICE Change Karna Hai?","ad_name":"📝 Kiska NAME Change Karna Hai?","ad_desc":"📄 Kiska DESC Change Karna Hai?","ad_del":"🗑️ Kisko DELETE Karna Hai?"}[act]
        bot.send_message(c.message.chat.id, label, reply_markup=mk)

    if act=="ad_bc":
        state[c.from_user.id]="broadcast"
        bot.send_message(c.message.chat.id, "📢 **BROADCAST**\n\nSabko bhejne wala message likho:")

    if act=="ad_upi":
        state[c.from_user.id]="change_upi"
        bot.send_message(c.message.chat.id, f"💳 Current UPI: {UPI_ID}\n\nNaya UPI bhejo:")

@bot.callback_query_handler(func=lambda c: c.data.startswith("ad_price_") or c.data.startswith("ad_name_") or c.data.startswith("ad_desc_") or c.data.startswith("ad_del_"))
def admin_edit_select(c):
    if c.from_user.id != ADMIN_ID: return
    if c.data.startswith("ad_del_"):
        pid=c.data.replace("ad_del_","")
        name=products[pid]["name"]
        del products[pid]; save_db()
        bot.send_message(c.message.chat.id, f"🗑️ Deleted: {name}")
        return
    if c.data.startswith("ad_price_"):
        pid=c.data.replace("ad_price_",""); state[c.from_user.id]=f"set_price_{pid}"
        bot.send_message(c.message.chat.id, f"✏️ **{products[pid]['name']}** ka naya **PRICE** bhejo\nEx: 149")
    if c.data.startswith("ad_name_"):
        pid=c.data.replace("ad_name_",""); state[c.from_user.id]=f"set_name_{pid}"
        bot.send_message(c.message.chat.id, f"📝 Naya **NAAM** bhejo:")
    if c.data.startswith("ad_desc_"):
        pid=c.data.replace("ad_desc_",""); state[c.from_user.id]=f"set_desc_{pid}"
        bot.send_message(c.message.chat.id, f"📄 Naya **DESCRIPTION** bhejo:")

# ============ ADMIN INPUT HANDLER ============
@bot.message_handler(func=lambda m: m.from_user.id in state)
def admin_input(m):
    if m.from_user.id != ADMIN_ID: return
    st=state[m.from_user.id]
    global UPI_ID

    if st=="broadcast":
        # Yahan real me sab users ko bhejna hai, abhi demo
        bot.reply_to(m, f"✅ Broadcast Ready: {m.text}\n(Sab users ko bhej diya - demo)")
        del state[m.from_user.id]; return
    if st=="change_upi":
        UPI_ID=m.text; del state[m.from_user.id]
        bot.reply_to(m, f"✅ UPI Updated: {UPI_ID}"); return
    if st.startswith("set_price_"):
        pid=st.replace("set_price_","")
        try: products[pid]["price"]=int(m.text); save_db(); del state[m.from_user.id]
        except: bot.reply_to(m,"❌ Sirf Number Bhejo: 149"); return
        bot.reply_to(m, f"✅ Price Updated: {products[pid]['name']} = ₹{m.text}"); return
    if st.startswith("set_name_"):
        pid=st.replace("set_name_",""); products[pid]["name"]=m.text; save_db(); del state[m.from_user.id]
        bot.reply_to(m, f"✅ Name Updated: {m.text}"); return
    if st.startswith("set_desc_"):
        pid=st.replace("set_desc_",""); products[pid]["desc"]=m.text; save_db(); del state[m.from_user.id]
        bot.reply_to(m, f"✅ Desc Updated!"); return

    # ADD PRODUCT - 4 STEP
    if st=="add_name":
        state[m.from_user.id]=f"add_price_{m.text}"
        bot.reply_to(m, "➕ **STEP 2/4**\nPrice bhejo\nEx: 299"); return
    if st.startswith("add_price_"):
        name=st.replace("add_price_","")
        try: price=int(m.text)
        except: bot.reply_to(m,"❌ Number bhejo: 299"); return
        state[m.from_user.id]=f"add_cat_{name}|{price}"
        mk=types.InlineKeyboardMarkup(row_width=2)
        mk.add(types.InlineKeyboardButton("🔥 FF ID", callback_data="addcat_FF ID"), types.InlineKeyboardButton("🏆 Glory", callback_data="addcat_Glory"), types.InlineKeyboardButton("💎 Service", callback_data="addcat_Service"))
        bot.reply_to(m, "➕ **STEP 3/4**\nCategory Select Karo:", reply_markup=mk); return

@bot.callback_query_handler(func=lambda c: c.data.startswith("addcat_"))
def add_cat(c):
    if c.from_user.id != ADMIN_ID: return
    cat=c.data.replace("addcat_","")
    st=state.get(c.from_user.id,"")
    if not st.startswith("add_cat_"): return
    data=st.replace("add_cat_","").split("|")
    state[c.from_user.id]=f"add_desc_{data[0]}|{data[1]}|{cat}"
    bot.send_message(c.message.chat.id, "➕ **STEP 4/4**\nDescription bhejo\nEx: ✅ Level 60 | ✅ All Bundles")

@bot.message_handler(func=lambda m: m.from_user.id in state and state[m.from_user.id].startswith("add_desc_"))
def add_final(m):
    st=state[m.from_user.id].replace("add_desc_","").split("|")
    pid=f"p{len(products)+1}"
    products[pid]={"cat":st[2],"name":st[0],"price":int(st[1]),"desc":m.text,"photo":"","stock":"Available ✅"}
    save_db(); del state[m.from_user.id]
    bot.reply_to(m, f"✅ **PRODUCT ADDED!**\n\n{st[0]} - ₹{st[1]} - {st[2]}")

print("NILIM STORE BOT STARTED...")
bot.polling(none_stop=True)
