from pyrogram import Client, filters
from pyrogram.types import InlineQueryResultArticle, InputTextMessageContent
from youtube_search import YoutubeSearch

# بيانات بوتك
BOT_TOKEN = "8764054116:AAFxsgWrN1nmxQW3cy3WfQBF0f_QpdFtyH8"
API_ID = 26569724 
API_HASH = "8c66e4a297e684074853039d9f584e27"

app = Client("RNK_Music", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_inline_query()
async def search(client, query):
    text = query.query
    if not text: return
    
    results = YoutubeSearch(text, max_results=5).to_dict()
    answers = []
    for r in results:
        answers.append(
            InlineQueryResultArticle(
                title=r['title'],
                thumb_url=r['thumbnails'][0],
                description=f"المدة: {r['duration']}",
                input_message_content=InputTextMessageContent(
                    f"🎵 **تم التشغيل عبر RNK**\n\n"
                    f"📺 **{r['title']}**\n"
                    f"🔗 https://www.youtube.com/watch?v={r['id']}"
                )
            )
        )
    await query.answer(answers)

app.run()
