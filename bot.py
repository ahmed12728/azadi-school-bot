import telebot
from telebot import types

TOKEN = "9057152934:AAFdNMQl4oG8FRKE7RxBMr5_0pRxgvZSApM"
bot = telebot.TeleBot(TOKEN)

# پۆلەکان
GRADES = ["پۆلی یەک", "پۆلی دوو", "پۆلی سێ"]

# بابەتەکانی پۆلی دوو بە هەمان ڕێکخستنی خۆت
GRADE2_SUBJECTS = [
    "کوردی",
    "عەرەبی",
    "ئنگلیزی",
    "ئاین",
    "تبیعیات",
    "تتبیقات",
    "تسمیم",
    "شبکات",
]

# هەنگاوی سێیەم (پێش، دوای، هەردووکی)
TERMS = ["پێش نیوەی ساڵ", "دووای نیوەی ساڵ", "هەردووکی"]


def grades_keyboard():
    kb = types.InlineKeyboardMarkup(row_width=1)
    for g in GRADES:
        kb.add(types.InlineKeyboardButton(text=g, callback_data=f"grade:{g}"))
    return kb


def grade2_subjects_keyboard():
    kb = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton(text=s, callback_data=f"sub2:{idx}")
        for idx, s in enumerate(GRADE2_SUBJECTS)
    ]
    kb.add(*buttons)
    kb.add(
        types.InlineKeyboardButton(
            text="⬅️ گەڕانەوە بۆ پۆلەکان", callback_data="back:grades"
        )
    )
    return kb


def terms_keyboard(sub_idx):
    kb = types.InlineKeyboardMarkup(row_width=1)
    for t_idx, term in enumerate(TERMS):
        kb.add(
            types.InlineKeyboardButton(
                text=term, callback_data=f"term:{sub_idx}:{t_idx}"
            )
        )
    kb.add(
        types.InlineKeyboardButton(
            text="⬅️ گەڕانەوە بۆ بابەتەکان", callback_data="back:sub2"
        )
    )
    return kb


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        "سڵاو بەخێربێی لە چی پۆلێکیت ؟",
        reply_markup=grades_keyboard(),
    )


@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    data = call.data

    if data == "back:grades":
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="سڵاو بەخێربێی لە چی پۆلێکیت ؟",
            reply_markup=grades_keyboard(),
        )
        bot.answer_callback_query(call.id)
        return

    if data == "back:sub2":
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text="لەچی بابەتێکدا پێویستیت بە یارمەتیە ؟",
            reply_markup=grade2_subjects_keyboard(),
        )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("grade:"):
        grade = data.split(":", 1)[1]
        if grade == "پۆلی دوو":
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text="لەچی بابەتێکدا پێویستیت بە یارمەتیە ؟",
                reply_markup=grade2_subjects_keyboard(),
            )
        else:
            bot.edit_message_text(
                chat_id=call.message.chat.id,
                message_id=call.message.message_id,
                text=f"بۆ {grade} لە ئێستادا هیچ زانیاریەک نیە .",
                reply_markup=grades_keyboard(),
            )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("sub2:"):
        sub_idx = int(data.split(":", 1)[1])
        subject_name = GRADE2_SUBJECTS[sub_idx]
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=f"چۆن لە بابەتی {subject_name} یارمەتیت بدەم ؟",
            reply_markup=terms_keyboard(sub_idx),
        )
        bot.answer_callback_query(call.id)
        return

    if data.startswith("term:"):
        _, sub_idx_str, _ = data.split(":")
        sub_idx = int(sub_idx_str)
        bot.send_message(
            chat_id=call.message.chat.id, text="لە ئێستادا هیچ زانیاریەک نیە ."
        )
        bot.answer_callback_query(call.id)
        return


print("AzadiSchool bot is running...")
bot.infinity_polling(skip_pending=True)
