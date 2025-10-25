import requests
import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json

# ========== CONFIGURATION ==========
OPENWEATHER_API_KEY = "YOUR_OPENWEATHER_API_KEY"
NEWS_API_KEY = "YOUR_NEWS_API_KEY"
CITY = "New York"

EMAIL_SENDER = "youremail@gmail.com"
EMAIL_PASSWORD = "yourpassword"  # Consider using environment variables for security
EMAIL_RECEIVER = "receiveremail@gmail.com"
# ==================================

def get_weather(city):
    """Fetch current weather from OpenWeatherMap"""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    response = requests.get(url).json()
    desc = response["weather"][0]["description"].capitalize()
    temp = response["main"]["temp"]
    feels_like = response["main"]["feels_like"]
    return f"🌤 Weather in {city}: {desc}, {temp}°C (feels like {feels_like}°C)"

def get_news():
    """Fetch top news headlines"""
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
    response = requests.get(url).json()
    articles = response["articles"][:5]
    headlines = [f"📰 {a['title']}" for a in articles if a.get('title')]
    return "\n".join(headlines)

def get_quote():
    """Fetch a motivational quote"""
    response = requests.get("https://api.quotable.io/random").json()
    return f"💡 Quote of the day: “{response['content']}” — {response['author']}"

def send_email(subject, body):
    """Send email summary"""
    msg = MIMEMultipart()
    msg['From'] = EMAIL_SENDER
    msg['To'] = EMAIL_RECEIVER
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)

def main():
    today = datetime.date.today().strftime("%A, %B %d, %Y")
    print("Generating your daily summary...\n")

    weather = get_weather(CITY)
    news = get_news()
    quote = get_quote()

    summary = f"""🗓 Good Morning!

Here’s your daily summary for {today}:

{weather}

Top News:
{news}

{quote}

Have a productive day! 🌟
"""

    print(summary)
    send_email(f"Your Daily Summary — {today}", summary)
    print("\n✅ Email sent successfully!")

if __name__ == "__main__":
    main()
