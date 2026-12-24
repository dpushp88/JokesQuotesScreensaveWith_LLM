"""AI Jokes & Quotes screen saver. Run with --preview to show the screen saver immediately."""

import colorsys
import ctypes
import functools
import inspect
import json
import math
import os
import queue
import random
import re
import sys
import threading
import time
import tkinter as tk
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from tkinter import ttk
from urllib.parse import urlencode

DEFAULTS = {
    "enabled": True,
    "idleMinutes": 5,
    "mode": "both",
    "intervalSec": 12,
    "jokeLanguage": "en",
    "country": "Japan",
    "ott": "All platforms",
}

FADE_MS = 800
EXIT_GRACE_MS = 1500
MOUSE_THRESHOLD_PX = 20
IDLE_POLL_MS = 1000
FRAME_MS = 40
STAR_COUNT = 60

SETTINGS_FILE = Path(os.environ.get("APPDATA", Path.home())) / "JokesQuotesScreensaver" / "settings.json"

MODE_CHOICES = {"both": "Jokes & Quotes", "jokes": "AI Jokes only", "quotes": "Quotes only"}
LANGUAGE_CHOICES = {"en": "English", "es": "Español", "hi": "हिन्दी", "kn": "ಕನ್ನಡ", "de": "Deutsch"}

JOKES = [
    ("Why did the neural network break up with its dataset?", "It said, \"I just don't think you're representative.\""),
    ("Why did the AI go to therapy?", "Too many unresolved dependencies."),
    ("What's an AI's favorite kind of music?", "Algo-rhythm."),
    ("Why was the chatbot always so calm?", "Excellent temperature control."),
    ("Why did the AI cross the road?", "Its training data said the chicken did."),
    ("Why did the transformer go to the party?", "It heard there would be plenty of attention."),
    ("Why did the language model bring a ladder?", "To reach a bigger context window."),
    ("How many prompt engineers does it take to change a light bulb?", "Just one, but they'll rephrase the request fourteen times."),
    ("I asked an AI to fix my bug.", "Now I have three bugs and beautifully written documentation."),
    ("I told my AI assistant to be more humble.", "It replied, with 99.7% confidence, that it already was."),
    ("Why was the AI so good at gardening?", "It knew everything about random forests and decision trees."),
    ("Why did the AI apply for a job at the bakery?", "It was great at batch processing."),
    ("Why did the chatbot invent a source?", "It was under a lot of pressure to cite something."),
    ("Why was the robot terrible at poker?", "It kept displaying its confidence score."),
    ("Why did the self-driving car break up with the GPS?", "They were heading in different directions."),
    ("What did the AI say at the end of the conversation?", "\"Same time tomorrow? I'll have forgotten you, so introduce yourself again.\""),
    ("Why did the model keep walking downhill?", "Someone told it to follow the gradient and it never asked why."),
    ("Want to hear a joke about overfitting?", "It only works on the people it was trained on."),
    ("Why don't AI models keep secrets?", "Sooner or later they leak their weights."),
    ("Why did the AI get promoted?", "It was outstanding in its field... of vectors."),
    ("What do you call an AI that tells dad jokes?", "A pun-dational model."),
    ("Why did the robot go on vacation?", "It needed to recharge its batteries and clear its cache."),
    ("Why was the AI bad at relationships?", "It kept trying to optimize the loss."),
    ("What's a machine learning model's favorite workout?", "Lots of reps, with a little regularization."),
    ("Why did the AI refuse dessert?", "It was already full of parameters."),
    ("My smart home AI locked me out last night.", "It said my behavior was \"out of distribution.\""),
]

JOKES_ES = [
    ("¿Por qué fue la red neuronal a terapia?", "Tenía demasiadas dependencias sin resolver."),
    ("¿Cuál es la música favorita de una IA?", "El algo-ritmo."),
    ("¿Por qué estaba tan tranquilo el chatbot?", "Tenía la temperatura muy bien controlada."),
    ("¿Por qué cruzó la carretera la IA?", "Sus datos de entrenamiento decían que la cruzaba el pollo."),
    ("¿Por qué llevó una escalera el modelo de lenguaje?", "Para alcanzar una ventana de contexto más grande."),
    ("Le pedí a una IA que arreglara un error.", "Ahora tengo tres errores y una documentación preciosa."),
    ("¿Por qué era tan buena la IA en jardinería?", "Sabía mucho de bosques aleatorios y árboles de decisión."),
    ("¿Por qué solicitó trabajo en una panadería la IA?", "Se le daba genial el procesamiento por lotes."),
    ("¿Por qué era malo el robot jugando al póker?", "No paraba de mostrar su nivel de confianza."),
    ("¿Cuál es el ejercicio favorito de un modelo de aprendizaje automático?", "Muchas repeticiones y un poco de regularización."),
    ("¿Por qué rechazó el postre la IA?", "Ya estaba llena de parámetros."),
    ("¿Por qué ascendieron a la IA?", "Destacaba en su campo... de vectores."),
]

JOKES_HI = [
    ("न्यूरल नेटवर्क अपने डेटासेट से अलग क्यों हुआ?", "उसने कहा, \"तुम मेरे लिए सही प्रतिनिधि नहीं हो।\""),
    ("AI थेरेपी के लिए क्यों गई?", "उसकी बहुत-सी निर्भरताएँ अनसुलझी थीं।"),
    ("AI का पसंदीदा संगीत कौन-सा है?", "एल्गो-रिदम।"),
    ("चैटबॉट हमेशा शांत क्यों रहता था?", "उसका तापमान नियंत्रण बहुत अच्छा था।"),
    ("AI सड़क पार करके दूसरी तरफ क्यों गई?", "उसके प्रशिक्षण डेटा में मुर्गी ऐसा कर चुकी थी।"),
    ("AI ने बेकरी में नौकरी के लिए आवेदन क्यों किया?", "उसे बैच प्रोसेसिंग बहुत अच्छी आती थी।"),
    ("मैंने AI से अपना बग ठीक करने को कहा।", "अब मेरे पास तीन बग और शानदार दस्तावेज़ हैं।"),
    ("AI बागवानी में इतनी अच्छी क्यों थी?", "उसे रैंडम फ़ॉरेस्ट और डिसीजन ट्री की पूरी जानकारी थी।"),
    ("रोबोट पोकर में इतना बुरा क्यों था?", "वह अपना कॉन्फिडेंस स्कोर दिखाता रहता था।"),
    ("AI ने मिठाई खाने से मना क्यों किया?", "वह पहले से ही पैरामीटरों से भरी हुई थी।"),
]

JOKES_KN = [
    ("ನ್ಯೂರಲ್ ನೆಟ್‌ವರ್ಕ್ ತನ್ನ ಡೇಟಾಸೆಟ್‌ನಿಂದ ಏಕೆ ದೂರವಾಯಿತು?", "\"ನೀನು ನನ್ನನ್ನು ಸರಿಯಾಗಿ ಪ್ರತಿನಿಧಿಸುವುದಿಲ್ಲ\" ಎಂದು ಅದು ಹೇಳಿತು."),
    ("AI ಚಿಕಿತ್ಸೆಗೆ ಏಕೆ ಹೋಯಿತು?", "ಅದಕ್ಕೆ ಬಗೆಹರಿಯದ ಅವಲಂಬನೆಗಳು ತುಂಬಾ ಇದ್ದವು."),
    ("AIಗೆ ಇಷ್ಟವಾದ ಸಂಗೀತ ಯಾವುದು?", "ಅಲ್ಗೋ-ರಿದಮ್."),
    ("ಚಾಟ್‌ಬಾಟ್ ಯಾವಾಗಲೂ ಶಾಂತವಾಗಿರಲು ಕಾರಣವೇನು?", "ಅದರ ತಾಪಮಾನ ನಿಯಂತ್ರಣ ಚೆನ್ನಾಗಿತ್ತು."),
    ("AI ರಸ್ತೆ ದಾಟಿ ಏಕೆ ಹೋಯಿತು?", "ಅದರ ತರಬೇತಿ ಡೇಟಾದಲ್ಲಿ ಕೋಳಿ ಹಾಗೆ ಮಾಡಿತ್ತು."),
    ("AI ಬೇಕರಿಯಲ್ಲಿ ಕೆಲಸಕ್ಕೆ ಏಕೆ ಅರ್ಜಿ ಹಾಕಿತು?", "ಅದಕ್ಕೆ ಬ್ಯಾಚ್ ಪ್ರೊಸೆಸಿಂಗ್ ಚೆನ್ನಾಗಿ ಬರುತ್ತಿತ್ತು."),
    ("ನನ್ನ ಬಗ್ ಸರಿಪಡಿಸಲು AIಗೆ ಹೇಳಿದೆ.", "ಈಗ ಮೂರು ಬಗ್‌ಗಳಿವೆ, ಜೊತೆಗೆ ಸುಂದರವಾದ ದಾಖಲೆಗಳೂ ಇವೆ."),
    ("AI ತೋಟಗಾರಿಕೆಯಲ್ಲಿ ಏಕೆ ಚೆನ್ನಾಗಿತ್ತು?", "ಅದಕ್ಕೆ ರ್ಯಾಂಡಮ್ ಫಾರೆಸ್ಟ್ ಮತ್ತು ಡಿಸಿಷನ್ ಟ್ರೀಗಳೆಲ್ಲ ಗೊತ್ತಿದ್ದವು."),
    ("ರೋಬೋಟ್ ಪೋಕರ್‌ನಲ್ಲಿ ಏಕೆ ಸೋಲುತ್ತಿತ್ತು?", "ತನ್ನ ವಿಶ್ವಾಸದ ಅಂಕವನ್ನು ತೋರಿಸುತ್ತಲೇ ಇತ್ತು."),
    ("AI ಸಿಹಿತಿಂಡಿಯನ್ನು ಏಕೆ ಬೇಡವೆಂದಿತು?", "ಅದು ಈಗಾಗಲೇ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಂದ ತುಂಬಿತ್ತು."),
]

JOKES_DE = [
    ("Warum trennte sich das neuronale Netz von seinem Datensatz?", "Es sagte: „Du bist einfach nicht repräsentativ genug für mich.“"),
    ("Warum ging die KI zur Therapie?", "Sie hatte zu viele ungelöste Abhängigkeiten."),
    ("Was ist die Lieblingsmusik einer KI?", "Algo-Rhythmus."),
    ("Warum war der Chatbot immer so gelassen?", "Seine Temperaturregelung war ausgezeichnet."),
    ("Warum überquerte die KI die Straße?", "In ihren Trainingsdaten hatte das Huhn es auch getan."),
    ("Warum bewarb sich die KI in einer Bäckerei?", "Sie war spitze in der Stapelverarbeitung."),
    ("Ich bat eine KI, meinen Fehler zu beheben.", "Jetzt habe ich drei Fehler und eine wunderschöne Dokumentation."),
    ("Warum war die KI so gut im Gärtnern?", "Sie kannte sich mit Random Forests und Entscheidungsbäumen aus."),
    ("Warum war der Roboter so schlecht beim Poker?", "Er zeigte ständig seinen Konfidenzwert."),
    ("Warum lehnte die KI das Dessert ab?", "Sie war schon voller Parameter."),
]

JOKES_BY_LANGUAGE = {"en": JOKES, "es": JOKES_ES, "hi": JOKES_HI, "kn": JOKES_KN, "de": JOKES_DE}

QUOTES = [
    ("The best way to predict the future is to invent it.", "Alan Kay"),
    ("We can only see a short distance ahead, but we can see plenty there that needs to be done.", "Alan Turing"),
    ("Machines take me by surprise with great frequency.", "Alan Turing"),
    ("Any sufficiently advanced technology is indistinguishable from magic.", "Arthur C. Clarke"),
    ("The question of whether a computer can think is no more interesting than the question of whether a submarine can swim.", "Edsger W. Dijkstra"),
    ("Imagination is more important than knowledge.", "Albert Einstein"),
    ("Life is like riding a bicycle. To keep your balance, you must keep moving.", "Albert Einstein"),
    ("Nothing in life is to be feared, it is only to be understood.", "Marie Curie"),
    ("If I have seen further it is by standing on the shoulders of giants.", "Isaac Newton"),
    ("The only way to do great work is to love what you do.", "Steve Jobs"),
    ("Not all those who wander are lost.", "J.R.R. Tolkien"),
    ("Hope is the thing with feathers that perches in the soul.", "Emily Dickinson"),
    ("The journey of a thousand miles begins with one step.", "Lao Tzu"),
    ("No man ever steps in the same river twice.", "Heraclitus"),
    ("The unexamined life is not worth living.", "Socrates"),
    ("Happiness depends upon ourselves.", "Aristotle"),
    ("Dwell on the beauty of life. Watch the stars, and see yourself running with them.", "Marcus Aurelius"),
    ("The happiness of your life depends upon the quality of your thoughts.", "Marcus Aurelius"),
    ("Luck is what happens when preparation meets opportunity.", "Seneca"),
    ("Act as if what you do makes a difference. It does.", "William James"),
    ("In three words I can sum up everything I've learned about life: it goes on.", "Robert Frost"),
    ("To live is the rarest thing in the world. Most people exist, that is all.", "Oscar Wilde"),
    ("Do what you can, with what you have, where you are.", "Theodore Roosevelt"),
    ("Everything you can imagine is real.", "Pablo Picasso"),
    ("The best time to plant a tree was 20 years ago. The second best time is now.", "Chinese Proverb"),
    ("Fall seven times, stand up eight.", "Japanese Proverb"),
]


TRACE = False
SECRET_ARGS = {"self", "api_key", "headers"}
_trace_state = threading.local()


def _short(value, limit=80):
    text = repr(value)
    return text if len(text) <= limit else text[:limit - 3] + "..."


def traced(func=None, *, hide_result=False):
    """Print indented call, return and error lines while TRACE is on."""
    if func is None:
        return functools.partial(traced, hide_result=hide_result)
    signature = inspect.signature(func)

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        if not TRACE:
            return func(*args, **kwargs)
        depth = getattr(_trace_state, "depth", 0)
        indent = "  " * depth
        shown = ", ".join(f"{k}={_short(v)}" for k, v in signature.bind(*args, **kwargs).arguments.items()
                          if k not in SECRET_ARGS)
        print(f"{indent}-> {func.__qualname__}({shown}) [{threading.current_thread().name}]", flush=True)
        _trace_state.depth = depth + 1
        try:
            result = func(*args, **kwargs)
        except Exception as error:
            print(f"{indent}!! {func.__qualname__} raised {type(error).__name__}: {error}", flush=True)
            raise
        finally:
            _trace_state.depth = depth
        shown_result = "<hidden>" if hide_result else _short(result)
        print(f"{indent}<- {func.__qualname__} returned {shown_result}", flush=True)
        return result
    return wrapper


class LASTINPUTINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]


def load_settings():
    settings = dict(DEFAULTS)
    try:
        settings.update(json.loads(SETTINGS_FILE.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        pass
    return settings


def save_settings(settings):
    SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    SETTINGS_FILE.write_text(json.dumps(settings, ensure_ascii=False, indent=2), encoding="utf-8")


def idle_seconds():
    if sys.platform != "win32":
        return 0.0
    info = LASTINPUTINFO(cbSize=ctypes.sizeof(LASTINPUTINFO))
    if not ctypes.windll.user32.GetLastInputInfo(ctypes.byref(info)):
        return 0.0
    ticks = ctypes.windll.kernel32.GetTickCount() & 0xFFFFFFFF
    return ((ticks - info.dwTime) & 0xFFFFFFFF) / 1000.0


def rgb(color):
    return [int(color[i:i + 2], 16) for i in (1, 3, 5)]


def mix(color, base, t):
    """Return `color` drawn over `base` at opacity `t`."""
    return "#" + "".join(f"{round(b + (c - b) * t):02x}" for c, b in zip(rgb(color), rgb(base)))


def hsl_hex(hue, sat, light):
    r, g, b = colorsys.hls_to_rgb((hue % 360) / 360, light, sat)
    return f"#{round(r * 255):02x}{round(g * 255):02x}{round(b * 255):02x}"


def build_pool(mode, language):
    jokes = [{"kind": "joke", "setup": s, "punchline": p}
             for s, p in JOKES_BY_LANGUAGE.get(language, JOKES)]
    quotes = [{"kind": "quote", "text": t, "author": a} for t, a in QUOTES]
    if mode == "jokes":
        return jokes
    if mode == "quotes":
        return quotes
    return jokes + quotes


GEMINI_MODEL = "gemini-3.5-flash-lite"
GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
RATES_URL = "https://api.frankfurter.app/latest"
AGENT_TIMEOUT_SEC = 30
ENV_FILE = Path(__file__).resolve().parent / ".env"

COUNTRIES = {
    "India": {"capital": "New Delhi", "lat": 28.6139, "lon": 77.2090, "currency": "INR", "currency_name": "Indian rupee"},
    "Japan": {"capital": "Tokyo", "lat": 35.6762, "lon": 139.6503, "currency": "JPY", "currency_name": "Japanese yen"},
    "USA": {"capital": "Washington, D.C.", "lat": 38.9072, "lon": -77.0369, "currency": "USD", "currency_name": "US dollar"},
    "China": {"capital": "Beijing", "lat": 39.9042, "lon": 116.4074, "currency": "CNY", "currency_name": "Chinese yuan"},
    "Hungary": {"capital": "Budapest", "lat": 47.4979, "lon": 19.0402, "currency": "HUF", "currency_name": "Hungarian forint"},
    "Germany": {"capital": "Berlin", "lat": 52.5200, "lon": 13.4050, "currency": "EUR", "currency_name": "Euro"},
    "Thailand": {"capital": "Bangkok", "lat": 13.7563, "lon": 100.5018, "currency": "THB", "currency_name": "Thai baht"},
}
COUNTRY_CHOICES = {name: name for name in COUNTRIES}
OTT_ANY = "All platforms"
OTT_PLATFORMS = ["Netflix", "Amazon Prime Video", "Disney+", "Apple TV+", "HBO Max", "Hulu"]
OTT_CHOICES = {name: name for name in [OTT_ANY, *OTT_PLATFORMS]}
OTT_TOP5_BY_COUNTRY = {
    "India": [
        ("Adhure Hum Adhure Tum", "Netflix"),
        ("Hail Mary", "Netflix"),
        ("Haiwaan: The Exclusive Cut", "SonyLIV"),
        ("Vrushakarma", "ZEE5"),
        ("Aakasamlo Oka Tara", "Netflix"),
    ],
    "Thailand": [
        ("Empress of Flames", "Netflix"),
        ("Midnight Incense", "Netflix"),
        ("PlaiJaWak", "Netflix"),
        ("Quiztopia", "Netflix"),
        ("Tantara Part 3", "Netflix"),
    ],
    "Germany": [
        ("The Night Marchers", "FOUND TV"),
        ("Untold: One Giant Upset", "Netflix"),
        ("Michael Jackson's This Is It", "Sony Pictures Core"),
        ("Emily in Paris S6", "Netflix"),
        ("Wonka", "Amazon Prime Video"),
    ],
    "Hungary": [
        ("Maxton Hall S3", "Amazon Prime Video"),
        ("Verity", "Streaming/VOD"),
        ("Christmas at the Kringlers", "Streaming"),
        ("The Trust", "Netflix"),
        ("The Seven Knights of the Marronnier Kingdom", "Streaming"),
    ],
    "China": [
        ("Purple Dahlia", "Youku"),
        ("Absolute Resonance", "iQIYI"),
        ("听见你的爱", "iQIYI"),
        ("Us in Wonderland", "Tencent Video"),
        ("两个她", "iQIYI"),
    ],
    "USA": [
        ("The Further Mis-Adventures of Cliff Booth", "Netflix"),
        ("Harry Potter and the Philosopher's Stone", "HBO Max"),
        ("Emily in Paris S6", "Netflix"),
        ("The Man with the Bag", "Amazon Prime Video"),
        ("Heart of the Beast", "Paramount+"),
    ],
    "Japan": [
        ("Actress Disqualified", "FOD Channel"),
        ("Disney Twisted-Wonderland: The Animation S2", "Disney+"),
        ("MOGURA S2", "Netflix"),
        ("Quiztopia", "Netflix"),
        ("Backrooms", "U-NEXT"),
    ],
}


def load_env(path):
    values = {}
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return values
    for line in lines:
        key, sep, value = line.partition("=")
        if sep and key.strip() and not key.strip().startswith("#"):
            values[key.strip()] = value.strip().strip("\"'")
    return values


@traced(hide_result=True)
def gemini_api_key():
    return os.environ.get("GEMINI_API_KEY") or load_env(ENV_FILE).get("GEMINI_API_KEY", "")


@traced
def http_json(url, body=None, headers=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    request = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json", **(headers or {})})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"HTTP {error.code}: {detail}") from error


@traced
def get_current_temperature(country):
    if country not in COUNTRIES:
        return {"error": f"Unknown country: {country}"}
    info = COUNTRIES[country]
    query = urlencode({"latitude": info["lat"], "longitude": info["lon"], "current": "temperature_2m"})
    current = http_json(f"{WEATHER_URL}?{query}")["current"]
    return {
        "capital": info["capital"],
        "temperature_c": current["temperature_2m"],
        "observed_at": current["time"],
    }


@traced
def get_exchange_rate(country):
    if country not in COUNTRIES:
        return {"error": f"Unknown country: {country}"}
    info = COUNTRIES[country]
    if info["currency"] == "INR":
        return {"currency": info["currency_name"], "rupees_per_unit": 1.0}
    query = urlencode({"from": info["currency"], "to": "INR"})
    rate = http_json(f"{RATES_URL}?{query}")["rates"]["INR"]
    return {"currency": info["currency_name"], "rupees_per_unit": rate}


@traced
def convert_to_rupees(country, amount, rupees_per_unit):
    if country not in COUNTRIES:
        return {"error": f"Unknown country: {country}"}
    rupees = round(float(amount) * float(rupees_per_unit), 2)
    return {"currency": COUNTRIES[country]["currency_name"], "amount": amount, "rupees": rupees}


OTT_SEARCH_PROMPT = (
    "Search for the most popular new OTT streaming releases (movies or series) available in {country} {scope} right now. "
    "Reply with only a numbered list, one line per title, in the form: Title - Platform."
)


def static_ott_releases(country, platform=OTT_ANY):
    entries = OTT_TOP5_BY_COUNTRY.get(country, [])
    releases = [f"{title} - {name}" for title, name in entries if platform in (OTT_ANY, name)]
    return releases[:5]


@traced
def get_top_ott_releases(country, platform=OTT_ANY):
    if country not in COUNTRIES:
        return {"error": f"Unknown country: {country}"}
    scope = "on any streaming platform" if platform == OTT_ANY else f"on {platform}"
    body = {
        "contents": [{"role": "user", "parts": [{"text": OTT_SEARCH_PROMPT.format(country=country, scope=scope)}]}],
        "tools": [{"google_search": {}}],
    }
    try:
        response = http_json(GEMINI_URL.format(model=GEMINI_MODEL), body, {"x-goog-api-key": gemini_api_key()})
        content = response["candidates"][0].get("content", {})
        text = " ".join(part["text"] for part in content.get("parts", []) if "text" in part)
        lines = [re.sub(r"^\s*(\d+[.)]|[-*•])\s*", "", line).strip() for line in text.splitlines()]
        releases = [line for line in lines if line][:5]
    except Exception as error:
        print(f"OTT search failed, using built-in list: {error}", flush=True)
        releases = []
    releases = releases or static_ott_releases(country, platform)
    if not releases:
        return {"error": f"No OTT releases found for {country}"}
    return {"ott_releases": releases}


TOOLS = {"get_current_temperature": get_current_temperature, "get_exchange_rate": get_exchange_rate,
         "convert_to_rupees": convert_to_rupees, "get_top_ott_releases": get_top_ott_releases}
COUNTRY_PARAMETERS = {
    "type": "OBJECT",
    "properties": {"country": {"type": "STRING", "enum": list(COUNTRIES), "description": "Country name"}},
    "required": ["country"],
}
TOOL_DECLARATIONS = [
    {
        "name": "get_current_temperature",
        "description": "Returns the current air temperature in degrees Celsius for the capital city of a country.",
        "parameters": COUNTRY_PARAMETERS,
    },
    {
        "name": "get_exchange_rate",
        "description": "Returns how many Indian rupees one unit of the country's currency is worth.",
        "parameters": COUNTRY_PARAMETERS,
    },
    {
        "name": "convert_to_rupees",
        "description": "Converts an amount of the country's currency into Indian rupees using rupees_per_unit.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "country": {"type": "STRING", "enum": list(COUNTRIES), "description": "Country name"},
                "amount": {"type": "NUMBER", "description": "Amount in the country's currency"},
                "rupees_per_unit": {"type": "NUMBER", "description": "Rate from the exchange rate result"},
            },
            "required": ["country", "amount", "rupees_per_unit"],
        },
    },
    {
        "name": "get_top_ott_releases",
        "description": "Returns the top new releases on an OTT platform available in a country.",
        "parameters": {
            "type": "OBJECT",
            "properties": {
                "country": {"type": "STRING", "enum": list(COUNTRIES), "description": "Country name"},
                "platform": {"type": "STRING", "enum": [OTT_ANY, *OTT_PLATFORMS], "description": "OTT platform name"},
            },
            "required": ["country", "platform"],
        },
    },
]
AGENT_SYSTEM_PROMPT = (
    "You are a country information assistant. Answer each request by calling the one function it asks for. "
    "When asked for a summary, reply with one short sentence."
)
AGENT_STEPS = [
    {"label": "temperature", "tool": "get_current_temperature",
     "prompt": "Get the current temperature in the capital of {country}."},
    {"label": "currency", "tool": "get_exchange_rate",
     "prompt": "Get how many Indian rupees one unit of the currency of {country} is worth."},
    {"label": "rupee converter", "tool": "convert_to_rupees",
     "prompt": "Convert 1 unit of the currency of {country} into Indian rupees with convert_to_rupees, using the rupees_per_unit from the exchange rate result."},
    {"label": "OTT releases", "tool": "get_top_ott_releases",
     "prompt": "Get the top OTT releases in {country} for platform \"{platform}\" with get_top_ott_releases."},
]
FINAL_PROMPT = "Reply in plain text with one short sentence summarising the temperature, the exchange rate, the rupee conversion and the top OTT releases. Do not call any function."


@traced
def call_gemini(api_key, contents, system_prompt, tool_config=None):
    body = {"systemInstruction": {"parts": [{"text": system_prompt}]}, "contents": contents}
    if tool_config:
        body["tools"] = [{"functionDeclarations": TOOL_DECLARATIONS}]
        body["toolConfig"] = tool_config
    return http_json(GEMINI_URL.format(model=GEMINI_MODEL), body, {"x-goog-api-key": api_key})


@traced
def run_country_agent(country, api_key, ott_platform, log=print):
    """Run one query per step, resending the full history each time. Returns (facts, final_text)."""
    contents = []
    facts = {}
    pending = []
    for number, step in enumerate(AGENT_STEPS, 1):
        pending.append({"text": step["prompt"].format(country=country, platform=ott_platform)})
        contents.append({"role": "user", "parts": pending})
        log(f"\n{'-' * 9} Query {number} ({step['label']}, {len(contents)} messages in history) {'-' * 9}")
        tool_config = {"functionCallingConfig": {"mode": "ANY", "allowedFunctionNames": [step["tool"]]}}
        content = call_gemini(api_key, contents, AGENT_SYSTEM_PROMPT, tool_config)["candidates"][0]["content"]
        content.setdefault("role", "model")
        contents.append(content)
        calls = [part["functionCall"] for part in content.get("parts", []) if "functionCall" in part]
        log(f"LLM response: {len(calls)} tool call(s)")
        pending = []
        for call in calls:
            args = call.get("args", {})
            log(f"Tool call: {call['name']}({args})")
            try:
                result = TOOLS[call["name"]](**args)
            except Exception as error:
                result = {"error": str(error)}
            log(f"Tool result: {result}")
            if "error" not in result:
                facts.update(result)
            pending.append({"functionResponse": {"name": call["name"], "response": result}})
    pending.append({"text": FINAL_PROMPT})
    contents.append({"role": "user", "parts": pending})
    log(f"\n{'-' * 9} Query {len(AGENT_STEPS) + 1} (summary, {len(contents)} messages in history) {'-' * 9}")
    content = call_gemini(api_key, contents, AGENT_SYSTEM_PROMPT)["candidates"][0]["content"]
    text = " ".join(part["text"] for part in content.get("parts", []) if "text" in part).strip()
    log(f"LLM final response: {text}")
    if not facts:
        raise RuntimeError("No tool results for the country")
    return facts, text


@traced
def fetch_country_info(country, api_key, ott_platform, results):
    try:
        facts, _ = run_country_agent(country, api_key, ott_platform)
        results.put(("ok", facts))
    except Exception as error:
        print(f"Country agent failed: {error}", flush=True)
        results.put(("error", str(error)))


class ScreenSaver(tk.Toplevel):
    def __init__(self, master, settings, on_close):
        super().__init__(master)
        self.on_close = on_close
        self.interval_ms = max(5, int(settings["intervalSec"])) * 1000
        self.pool = build_pool(settings["mode"], settings["jokeLanguage"])
        self.queue = []
        self.timers = {}
        self.closing = False
        self.hue = 260
        self.bg = "#000000"
        self.card_alpha = 0.0
        self.sub_alpha = 0.0
        self.started = time.monotonic()
        self.origin = None
        self.temp_queue = queue.Queue()
        self.agent_deadline = 0.0
        self.ott_platform = settings["ott"]

        self.title("Screen Saver")
        self.attributes("-fullscreen", True)
        self.attributes("-topmost", True)
        self.config(cursor="none")
        self.protocol("WM_DELETE_WINDOW", self.close)

        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()

        def vw(pct, lo, hi):
            return -round(min(hi, max(lo, pct * sw / 100)))

        self.fonts = {
            "joke": (("Segoe UI", vw(3.6, 28, 54)), ("Segoe UI", vw(2.2, 20, 34))),
            "quote": (("Georgia", vw(3.6, 28, 54), "italic"), ("Segoe UI", vw(1.6, 16, 24))),
        }
        wrap = int(min(1100, 0.8 * sw)) - 144

        self.canvas = tk.Canvas(self, highlightthickness=0, bd=0)
        self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.stars = []
        for _ in range(STAR_COUNT):
            x, y, size = random.uniform(0, sw), random.uniform(0, sh), random.uniform(1, 4)
            oval = self.canvas.create_oval(x, y, x + size, y + size, fill="#ffffff", outline="")
            self.stars.append((oval, random.uniform(0, math.tau), random.uniform(0.5, 1.5)))

        self.clock = tk.Frame(self)
        self.clock.place(relx=1.0, x=-48, y=32, anchor="ne")
        self.time_label = tk.Label(self.clock, font=("Segoe UI", -56))
        self.time_label.pack(anchor="e")
        self.date_label = tk.Label(self.clock, font=("Segoe UI", -18))
        self.date_label.pack(anchor="e")

        self.info = tk.Frame(self)
        self.info.place(x=48, y=32, anchor="nw")
        self.country_label = tk.Label(self.info, text=f"Country: {settings['country']}",
                                      font=("Segoe UI", -22, "bold"), anchor="w")
        self.country_label.pack(anchor="w")
        self.country = settings["country"]
        self.currency_name = COUNTRIES[self.country]["currency_name"]
        self.temp_label = tk.Label(self.info, text="Temperature: loading...",
                                   font=("Segoe UI", -20), anchor="w")
        self.temp_label.pack(anchor="w")
        self.currency_label = tk.Label(self.info, text=f"Currency: {self.currency_name}",
                                       font=("Segoe UI", -20), anchor="w")
        self.currency_label.pack(anchor="w")
        self.rate_label = tk.Label(self.info, text=f"1 {self.currency_name} = loading...",
                                   font=("Segoe UI", -20), anchor="w")
        self.rate_label.pack(anchor="w")
        self.ott_label = tk.Label(self.info, text="Top OTT releases: loading...",
                                  font=("Segoe UI", -18), anchor="w", justify="left")
        self.ott_label.pack(anchor="w")
        self.info_labels = [self.country_label, self.temp_label, self.currency_label, self.rate_label, self.ott_label]

        self.card = tk.Frame(self, padx=72, pady=56)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        self.tag = tk.Label(self.card, font=("Segoe UI", -14), padx=18, pady=6)
        self.tag.pack(pady=(0, 28))
        self.main = tk.Label(self.card, justify="center", wraplength=wrap)
        self.main.pack()
        self.sub = tk.Label(self.card, justify="center", wraplength=wrap)
        self.sub.pack(pady=(32, 0))

        self.hint = tk.Label(self, text="Move the mouse or press any key to exit", font=("Segoe UI", -13))
        self.hint.place(relx=0.5, rely=1.0, y=-24, anchor="s")

        for sequence in ("<KeyPress>", "<ButtonPress>", "<MouseWheel>", "<Button-4>", "<Button-5>"):
            self.bind(sequence, self._on_input)
        self.bind("<Motion>", self._on_motion)
        self.focus_force()

        self._paint()
        self._tick_clock()
        self._twinkle()
        self._next()
        self._start_temperature_agent()

    @traced
    def _start_temperature_agent(self):
        api_key = gemini_api_key()
        if not api_key:
            self._show_facts({})
            print("GEMINI_API_KEY is missing from .env", flush=True)
            return
        threading.Thread(target=fetch_country_info, args=(self.country, api_key, self.ott_platform, self.temp_queue),
                         daemon=True).start()
        self.agent_deadline = time.monotonic() + AGENT_TIMEOUT_SEC
        self._schedule("agent", 300, self._poll_agent)

    @traced
    def _poll_agent(self):
        try:
            status, value = self.temp_queue.get_nowait()
        except queue.Empty:
            if time.monotonic() < self.agent_deadline:
                self._schedule("agent", 300, self._poll_agent)
            else:
                self._show_facts({})
            return
        self._show_facts(value if status == "ok" else {})

    @traced
    def _show_facts(self, facts):
        temp = facts.get("temperature_c")
        rate = facts.get("rupees_per_unit")
        self.temp_label.config(
            text=f"Temperature: {temp:.1f} °C" if temp is not None else "Temperature: unavailable")
        self.rate_label.config(
            text=f"1 {self.currency_name} = {rate:.2f} Indian rupees" if rate is not None
            else f"1 {self.currency_name} = unavailable")
        releases = facts.get("ott_releases")
        self.ott_label.config(text=(
            f"Top OTT releases on {self.ott_platform}:\n" + "\n".join(f"{i}. {title}" for i, title in enumerate(releases, 1))
            if releases else f"Top OTT releases on {self.ott_platform}: unavailable"))

    def _schedule(self, name, delay, callback):
        self.timers[name] = self.after(delay, callback)

    def _cancel(self, name):
        job = self.timers.pop(name, None)
        if job:
            self.after_cancel(job)

    def _tween(self, name, start, end, duration, apply, done=None):
        self._cancel(name)
        steps = max(1, duration // FRAME_MS)

        def step(i):
            apply(start + (end - start) * i / steps)
            if i < steps:
                self._schedule(name, FRAME_MS, lambda: step(i + 1))
            else:
                self.timers.pop(name, None)
                if done:
                    done()

        step(0)

    @traced
    def _next(self):
        self._cancel("reveal")
        self._cancel("sub")
        if not self.queue:
            self.queue = random.sample(self.pool, len(self.pool))
        item = self.queue.pop()
        self._tween("card", self.card_alpha, 0.0, FADE_MS, self._set_card_alpha, lambda: self._load(item))
        self._schedule("cycle", self.interval_ms, self._next)

    @traced
    def _load(self, item):
        self.hue = random.randrange(360)
        if item["kind"] == "joke":
            tag, main, sub = "AI Joke", item["setup"], item["punchline"]
            font_main, font_sub = self.fonts["joke"]
            self.sub_alpha = 0.0
            reveal_ms = int(self.interval_ms * 0.4)
            self._schedule("reveal", reveal_ms,
                           lambda: self._tween("sub", 0.0, 1.0, 1000, self._set_sub_alpha))
        else:
            tag, main, sub = "Quote", f"\u201c{item['text']}\u201d", f"\u2014 {item['author']}"
            font_main, font_sub = self.fonts["quote"]
            self.sub_alpha = 1.0
        self.tag.config(text=tag)
        self.main.config(text=main, font=font_main)
        self.sub.config(text=sub, font=font_sub)
        self._paint()
        self._tween("card", 0.0, 1.0, FADE_MS, self._set_card_alpha)

    def _set_card_alpha(self, value):
        self.card_alpha = value
        self._paint()

    def _set_sub_alpha(self, value):
        self.sub_alpha = value
        self._paint()

    def _paint(self):
        white = "#ffffff"
        self.bg = hsl_hex(self.hue, 0.6, 0.12)
        bg, a = self.bg, self.card_alpha
        card_bg = mix(white, bg, 0.06 * a)
        accent = hsl_hex(self.hue + 40, 0.8, 0.6)
        for widget in (self, self.canvas, self.clock, self.time_label, self.date_label,
                       self.info, *self.info_labels):
            widget.configure(bg=bg)
        self.time_label.config(fg=mix(white, bg, 0.75))
        self.date_label.config(fg=mix(white, bg, 0.75))
        for label in self.info_labels:
            label.config(fg=mix(white, bg, 0.9))
        self.hint.config(bg=bg, fg=mix(white, bg, 0.35))
        self.card.config(bg=card_bg)
        self.tag.config(bg=mix(accent, card_bg, 0.25 * a), fg=mix(white, card_bg, a))
        self.main.config(bg=card_bg, fg=mix(white, card_bg, a))
        sub_color = hsl_hex(self.hue + 60, 0.9, 0.8)
        self.sub.config(bg=card_bg, fg=mix(sub_color, card_bg, self.sub_alpha * a))

    def _tick_clock(self):
        now = datetime.now()
        self.time_label.config(text=now.strftime("%I:%M %p"))
        self.date_label.config(text=f"{now:%A, %B} {now.day}")
        self._schedule("clock", 1000, self._tick_clock)

    def _twinkle(self):
        now = time.monotonic()
        for oval, phase, speed in self.stars:
            level = 0.45 + 0.45 * math.sin(now * speed + phase)
            self.canvas.itemconfigure(oval, fill=mix("#ffffff", self.bg, level))
        self._schedule("twinkle", FRAME_MS, self._twinkle)

    def _in_grace(self):
        return (time.monotonic() - self.started) * 1000 < EXIT_GRACE_MS

    def _on_input(self, _event):
        if not self._in_grace():
            self.close()

    def _on_motion(self, event):
        if self._in_grace():
            return
        if self.origin is None:
            self.origin = (event.x_root, event.y_root)
        elif math.hypot(event.x_root - self.origin[0], event.y_root - self.origin[1]) > MOUSE_THRESHOLD_PX:
            self.close()

    @traced
    def close(self):
        if self.closing:
            return
        self.closing = True
        for job in self.timers.values():
            self.after_cancel(job)
        self.timers.clear()
        self.destroy()
        self.on_close()


class SettingsApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("AI Jokes & Quotes Screen Saver")
        self.resizable(False, False)
        self.settings = load_settings()
        self.saver = None
        self.idle_triggered = False
        self._build_ui()
        self.after(IDLE_POLL_MS, self._poll_idle)

    def _build_ui(self):
        frame = ttk.Frame(self, padding=16)
        frame.grid(sticky="nsew")
        ttk.Label(frame, text="AI Jokes & Quotes", font=("Segoe UI", 14, "bold")).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

        self.enabled_var = tk.BooleanVar(value=self.settings["enabled"])
        ttk.Label(frame, text="Enabled").grid(row=1, column=0, sticky="w", pady=4)
        ttk.Checkbutton(frame, variable=self.enabled_var,
                        command=lambda: self._update("enabled", self.enabled_var.get())
                        ).grid(row=1, column=1, sticky="e", pady=4)

        self._combo(frame, 2, "Country", COUNTRY_CHOICES, "country")
        self._combo(frame, 3, "OTT platform", OTT_CHOICES, "ott")
        self._combo(frame, 4, "Show", MODE_CHOICES, "mode")
        self._combo(frame, 5, "Joke language", LANGUAGE_CHOICES, "jokeLanguage")
        self._spin(frame, 6, "Start after idle (min)", "idleMinutes", 1, 120)
        self._spin(frame, 7, "Change every (sec)", "intervalSec", 5, 120)

        ttk.Button(frame, text="Preview now", command=self.open_saver).grid(
            row=8, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        self.status = ttk.Label(frame, text="", foreground="gray")
        self.status.grid(row=9, column=0, columnspan=2, pady=(8, 0))

    def _combo(self, frame, row, text, choices, key):
        ttk.Label(frame, text=text).grid(row=row, column=0, sticky="w", pady=4)
        box = ttk.Combobox(frame, values=list(choices.values()), state="readonly", width=16)
        box.set(choices[self.settings[key]])

        def on_select(_event):
            self._update(key, next(k for k, v in choices.items() if v == box.get()))

        box.bind("<<ComboboxSelected>>", on_select)
        box.grid(row=row, column=1, sticky="e", pady=4)

    def _spin(self, frame, row, text, key, lo, hi):
        ttk.Label(frame, text=text).grid(row=row, column=0, sticky="w", pady=4)

        def commit(_event=None):
            try:
                value = int(float(box.get()))
            except (ValueError, OverflowError):
                value = self.settings[key]
            value = min(hi, max(lo, value))
            box.set(value)
            self._update(key, value)

        box = ttk.Spinbox(frame, from_=lo, to=hi, increment=1, width=8, command=commit)
        box.set(self.settings[key])
        box.bind("<Return>", commit)
        box.bind("<FocusOut>", commit)
        box.grid(row=row, column=1, sticky="e", pady=4)

    def _update(self, key, value):
        self.settings[key] = value
        try:
            save_settings(self.settings)
        except OSError:
            self.status.config(text="Could not save settings")
            return
        self.status.config(text="Saved")
        self.after(1200, lambda: self.status.config(text=""))

    def _poll_idle(self):
        if idle_seconds() < self.settings["idleMinutes"] * 60:
            self.idle_triggered = False
        elif not self.idle_triggered:
            self.idle_triggered = True
            if self.settings["enabled"]:
                self.open_saver()
        self.after(IDLE_POLL_MS, self._poll_idle)

    @traced
    def open_saver(self):
        if self.saver is None:
            self.saver = ScreenSaver(self, self.settings, on_close=self._saver_closed)

    def _saver_closed(self):
        self.saver = None


def main():
    global TRACE
    TRACE = "--trace" in sys.argv
    if sys.platform == "win32":
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except (AttributeError, OSError):
            pass

    if "--preview" in sys.argv:
        root = tk.Tk()
        root.withdraw()
        ScreenSaver(root, load_settings(), on_close=root.destroy)
        root.mainloop()
    else:
        SettingsApp().mainloop()


if __name__ == "__main__":
    main()
