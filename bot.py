from telegram.ext import *
from telegram import ReplyKeyboardMarkup
from db import next_leave_id, save_report
from pdf_engine import build_pdf
TOKEN = "8342587582:AAHBNoMDsD2C3p0YOY1vMdhV-PhYC-aeIRU"
ADMIN = 6656024404

FIELDS = [
 ("name","الاسم"),
 ("national_id","رقم الهوية"),
]

ASK = 0

async def start(update,ctx):
    kb=[["إنشاء تقرير","استيراد Excel"]]
    await update.message.reply_text(
        "لوحة النظام",
        reply_markup=ReplyKeyboardMarkup(kb,resize_keyboard=True)
    )

async def new_report(update,ctx):
    ctx.user_data["data"]={}
    ctx.user_data["i"]=0
    ctx.user_data["data"]["leave_id"]=next_leave_id()
    await update.message.reply_text(FIELDS[0][1])
    return ASK

async def collect(update,ctx):
    i=ctx.user_data["i"]
    k,_=FIELDS[i]
    ctx.user_data["data"][k]=update.message.text

    i+=1
    if i==len(FIELDS):
        data=ctx.user_data["data"]
        pdf=build_pdf("seha.pdf",data)
        save_report(data)
        await update.message.reply_document(open(pdf,"rb"))
        return ConversationHandler.END

    ctx.user_data["i"]=i
    await update.message.reply_text(FIELDS[i][1])
    return ASK


app = ApplicationBuilder().token(TOKEN).build()

conv = ConversationHandler(
 entry_points=[MessageHandler(filters.Regex("إنشاء"),new_report)],
 states={ASK:[MessageHandler(filters.TEXT,collect)]},
 fallbacks=[]
)

app.add_handler(CommandHandler("start",start))
app.add_handler(conv)

app.run_polling()
