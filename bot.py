if update.message.photo:
            msg_type = "photo"
            file_id = update.message.photo[-1].file_id
            content = "📷 عکس"

        elif update.message.document:
            msg_type = "file"
            file_id = update.message.document.file_id
            content = "📎 فایل"

        elif update.message.voice:
            msg_type = "voice"
            file_id = update.message.voice.file_id
            content = "🎤 ویس"

        ticket_id = save_ticket(uid, user.username, content, file_id, msg_type)

        # send to admins
        for admin in ADMIN_IDS:
            msg = await context.bot.send_message(
                chat_id=admin,
                text=f"""
🎫 Ticket #{ticket_id}

👤 @{user.username}
🆔 {uid}

📝 {content}

💬 Reply by replying to this message
"""
            )

            reply_map[msg.message_id] = uid

        await update.message.reply_text(f"✅ تیکت ثبت شد #{ticket_id}")

        user_state[uid] = False
        return

    # ---------- ADMIN REPLY ----------
    if uid in ADMIN_IDS and update.message.reply_to_message:

        msg_id = update.message.reply_to_message.message_id

        if msg_id in reply_map:

            target = reply_map[msg_id]

            await context.bot.send_message(
                chat_id=target,
                text=f"📩 پاسخ پشتیبانی:\n\n{text}"
            )

            await update.message.reply_text("✅ ارسال شد")


# ---------------- RUN ----------------
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(MessageHandler(filters.ALL, handle))

app.run_polling()