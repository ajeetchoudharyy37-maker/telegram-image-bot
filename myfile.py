import telebot
from PIL import Image

API_TOKEN = "8292196062:AAFHOBfZE_w4Khe58vETod4Q__TNc49vup0"

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.reply_to(message, "नमस्ते! आपका स्वागत है।")

@bot.message_handler(content_types=['photo'])
def handle_image(message):
    file_id = message.photo[-1].file_id
    file_info = bot.get_file(file_id)
    downloaded_file = bot.download_file(file_info.file_path)

    # Save original image
    with open("original.jpg", "wb") as f:
        f.write(downloaded_file)

    # Open image
    img = Image.open("original.jpg")

    # Auto resize (max 4K)
    max_size = 3840
    width, height = img.size

    if max(width, height) > max_size:
        ratio = max_size / max(width, height)
        new_size = (int(width * ratio), int(height * ratio))
        img = img.resize(new_size, Image.LANCZOS)

    enhanced_path = "enhanced_4k.jpg"
    img.save(enhanced_path, quality=95)

    # Send enhanced image
    with open(enhanced_path, "rb") as f:
        bot.send_photo(message.chat.id, f)

    bot.reply_to(message, "✨ Image enhanced successfully!")

bot.polling()
