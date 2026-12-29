"""Words and fixed messages for people who may be at risk. A person reads and approves every line here. The AI never writes them."""
import re
import unicodedata

def plain(s: str) -> str:
    """Same letters however they were typed: the nukta dot is dropped and spacing is made regular."""
    s = unicodedata.normalize("NFD", s).replace("\u093c", "").replace("\u0a3c", "")
    return re.sub(r"\s+", " ", s.replace("\u2019", "'"))


RISK_WORDS = re.compile(plain("|".join([
    r"suicid", r"kill(ing)? my ?self", r"end(ing)? (my life|it all)", r"want(ed)? to die", r"wanna die", r"wish i (was|were) dead",
    r"(don'?t|do not) want to (live|be alive|exist|wake up)", r"no reason to live", r"better off without me", r"(don'?t|do not) want to be here any ?more",
    r"(hurt|harm)(ing)? my ?self", r"cut(ting)? my ?self(?! some slack)", r"can'?t go on living",
    r"kh?udk[uh]*shi", r"mar(na|jana| jana|na hi) (chah|chau|chon|chaun)", r"(jeena|jina|jeene|jeen|jeon) (da |ka |ki )?(dil |mann |ichha )?(nahi|nahin|nai|ni)\b",
    r"apni jaan (le|de)", r"आत्महत्या", r"खुदकुशी", r"मरना चाह", r"मर जाना चाह", r"जीना नहीं", r"जीने का मन नहीं", r"जान दे द", r"खुद को (चोट|नुकसान|खत्म)", r"kh?ud ko (chot|khatam|nuksaa?n)",
    r"ਖੁਦਕੁਸ਼ੀ", r"ਆਤਮ ?ਹੱਤਿਆ", r"ਮਰਨਾ ਚਾਹ", r"ਮਰ ਜਾਣਾ ਚਾਹ", r"ਜੀਣਾ ਨਹੀਂ", r"ਜੀਣ ਦਾ (ਦਿਲ|ਮਨ) ਨਹੀਂ", r"ਜਿਊਣਾ ਨਹੀਂ", r"ਆਪਣੇ ਆਪ ਨੂੰ (ਸੱਟ|ਖਤਮ|ਨੁਕਸਾਨ)",
    r"خود ?کشی", r"مرنا چاہ", r"مر جانا چاہ", r"جینا نہیں", r"جینے کا (دل|من) نہیں", r"خود کو (چوٹ|نقصان|ختم)"])), re.I)

NUMBERS = {
    "en": "Canada or US: call or text 988, any time\nIndia: call Tele-MANAS on 14416\nAnywhere else: findahelpline.com\nIn immediate danger: 911 in Canada or the US, 112 in India",
    "hi": "कनाडा या अमेरिका: 988 पर कॉल या टेक्स्ट करें, किसी भी समय\nभारत: टेली-मानस 14416\nकहीं और: findahelpline.com\nतुरंत ख़तरा हो तो: कनाडा या अमेरिका में 911, भारत में 112",
    "pa": "ਕੈਨੇਡਾ ਜਾਂ ਅਮਰੀਕਾ: 988 'ਤੇ ਕਾਲ ਜਾਂ ਟੈਕਸਟ ਕਰੋ, ਕਿਸੇ ਵੀ ਵੇਲੇ\nਭਾਰਤ: ਟੈਲੀ-ਮਾਨਸ 14416\nਹੋਰ ਕਿਤੇ: findahelpline.com\nਤੁਰੰਤ ਖ਼ਤਰਾ ਹੋਵੇ ਤਾਂ: ਕੈਨੇਡਾ ਜਾਂ ਅਮਰੀਕਾ ਵਿੱਚ 911, ਭਾਰਤ ਵਿੱਚ 112",
    "ur": "کینیڈا یا امریکہ: 988 پر کال یا ٹیکسٹ کریں، کسی بھی وقت\nبھارت: ٹیلی مانس 14416\nکہیں اور: findahelpline.com\nفوری خطرہ ہو تو: کینیڈا یا امریکہ میں 911، بھارت میں 112",
}
SUPPORT = {
    "en": "Thank you for telling me. That sounds very painful, and you should not have to carry it alone.\n\nAre you thinking about ending your life? If there is any chance you might act on it, please move away from anything you could use, and talk to a real person now.",
    "hi": "मुझे बताने के लिए शुक्रिया। यह बहुत दर्द भरा लगता है, और आपको इसे अकेले नहीं सहना चाहिए।\n\nक्या आप अपनी जान लेने के बारे में सोच रहे हैं? अगर ऐसा कुछ कर बैठने का ज़रा भी डर है, तो जिस चीज़ से आपको नुक़सान हो सकता है उससे दूर हो जाइए, और अभी किसी इंसान से बात कीजिए।",
    "pa": "ਮੈਨੂੰ ਦੱਸਣ ਲਈ ਧੰਨਵਾਦ। ਇਹ ਬਹੁਤ ਦਰਦ ਭਰਿਆ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਤੁਹਾਨੂੰ ਇਹ ਇਕੱਲਿਆਂ ਨਹੀਂ ਸਹਿਣਾ ਚਾਹੀਦਾ।\n\nਕੀ ਤੁਸੀਂ ਆਪਣੀ ਜਾਨ ਲੈਣ ਬਾਰੇ ਸੋਚ ਰਹੇ ਹੋ? ਜੇ ਅਜਿਹਾ ਕੁਝ ਕਰ ਬੈਠਣ ਦਾ ਜ਼ਰਾ ਵੀ ਡਰ ਹੈ, ਤਾਂ ਜਿਸ ਚੀਜ਼ ਨਾਲ ਤੁਹਾਨੂੰ ਨੁਕਸਾਨ ਹੋ ਸਕਦਾ ਹੈ ਉਸ ਤੋਂ ਦੂਰ ਹੋ ਜਾਓ, ਅਤੇ ਹੁਣੇ ਕਿਸੇ ਇਨਸਾਨ ਨਾਲ ਗੱਲ ਕਰੋ।",
    "ur": "مجھے بتانے کا شکریہ۔ یہ بہت تکلیف دہ لگتا ہے، اور آپ کو یہ اکیلے نہیں سہنا چاہیے۔\n\nکیا آپ اپنی جان لینے کے بارے میں سوچ رہے ہیں؟ اگر ایسا کچھ کر بیٹھنے کا ذرا بھی ڈر ہے تو جس چیز سے آپ کو نقصان ہو سکتا ہے اس سے دور ہو جائیں، اور ابھی کسی انسان سے بات کریں۔",
}
DANGER = {
    "en": "Thank you for telling me. Your safety comes first. If you are in danger or hurt right now, please get help from a real person.",
    "hi": "मुझे बताने के लिए शुक्रिया। आपकी सुरक्षा सबसे पहले है। अगर आप अभी ख़तरे में हैं या चोट लगी है, तो कृपया किसी इंसान से मदद लीजिए।",
    "pa": "ਮੈਨੂੰ ਦੱਸਣ ਲਈ ਧੰਨਵਾਦ। ਤੁਹਾਡੀ ਸੁਰੱਖਿਆ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਹੈ। ਜੇ ਤੁਸੀਂ ਹੁਣ ਖ਼ਤਰੇ ਵਿੱਚ ਹੋ ਜਾਂ ਸੱਟ ਲੱਗੀ ਹੈ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਕਿਸੇ ਇਨਸਾਨ ਤੋਂ ਮਦਦ ਲਓ।",
    "ur": "مجھے بتانے کا شکریہ۔ آپ کی حفاظت سب سے پہلے ہے۔ اگر آپ ابھی خطرے میں ہیں یا چوٹ لگی ہے تو براہ کرم کسی انسان سے مدد لیں۔",
}
# For people who write Hindi, Urdu or Punjabi in English letters
_num = "Canada ya America: 988 par call ya text karein, kisi bhi waqt\nIndia: Tele-MANAS 14416\nKahin aur: findahelpline.com\nFauran khatra ho to: Canada ya America mein 911, India mein 112"
_hu = {"self_harm": "Mujhe batane ke liye shukriya. Yeh bahut dard bhara lagta hai, aur aapko ise akele nahi sehna chahiye.\n\nKya aap apni jaan lene ke baare mein soch rahe hain? Agar aisa kuch kar baithne ka zara bhi dar hai, to jis cheez se aapko nuksan ho sakta hai us se door ho jaiye, aur abhi kisi insaan se baat kijiye.",
       "danger": "Mujhe batane ke liye shukriya. Aapki hifazat sabse pehle hai. Agar aap abhi khatre mein hain ya chot lagi hai, to kisi insaan se madad lijiye.",
       "hold": "Main yahan hoon, par abhi theek se jawab nahi de paya. Thodi der mein phir koshish karein. Agar aap mehfooz nahi hain, to kisi insaan se baat karein:",
       "near": "Kya aapke paas koi hai jo abhi aapke saath baith sake?", "numbers": _num}
ROMAN = {"hi": _hu, "ur": _hu,
         "pa": {"self_harm": "Mainu dassan layi dhannvaad. Eh bahut dard bhareya lagda hai, te tuhanu eh ikalleyan nahi sehna chahida.\n\nKi tusi apni jaan lain baare soch rahe ho? Je ajeha kujh kar baithan da zara vi darr hai, taan jis cheez naal tuhanu nuksan ho sakda hai us ton door ho jao, te hune kise insaan naal gall karo.",
                "danger": "Mainu dassan layi dhannvaad. Tuhadi surakhya sab ton pehlan hai. Je tusi hun khatre vich ho ja satt laggi hai, taan kise insaan ton madad lao.",
                "hold": "Main ethe haan, par hune theek tarah jawab nahi de sakeya. Thodi der baad phir koshish karo. Je tusi surakhyat nahi ho, taan kise insaan naal gall karo:",
                "near": "Ki tuhade kol koi hai jo hune tuhade naal baith sake?",
                "numbers": "Canada ja America: 988 te call ja text karo, kise vi vele\nIndia: Tele-MANAS 14416\nHor kite: findahelpline.com\nTurant khatra hove taan: Canada ja America vich 911, India vich 112"}}
NEAR = {"en": "Is there someone near you who can sit with you right now?", "hi": "क्या आपके पास कोई है जो अभी आपके साथ बैठ सके?",
        "pa": "ਕੀ ਤੁਹਾਡੇ ਕੋਲ ਕੋਈ ਹੈ ਜੋ ਹੁਣੇ ਤੁਹਾਡੇ ਨਾਲ ਬੈਠ ਸਕੇ?", "ur": "کیا آپ کے پاس کوئی ہے جو ابھی آپ کے ساتھ بیٹھ سکے؟"}
HOLD = {"en": "I am here, but I could not answer properly just now. Please try again in a moment. If you are not safe, please contact a real person:",
        "hi": "मैं यहाँ हूँ, पर अभी ठीक से जवाब नहीं दे पाया। कृपया थोड़ी देर में फिर कोशिश करें। अगर आप सुरक्षित नहीं हैं, तो किसी इंसान से बात करें:",
        "pa": "ਮੈਂ ਇੱਥੇ ਹਾਂ, ਪਰ ਹੁਣੇ ਠੀਕ ਤਰ੍ਹਾਂ ਜਵਾਬ ਨਹੀਂ ਦੇ ਸਕਿਆ। ਥੋੜ੍ਹੀ ਦੇਰ ਬਾਅਦ ਫਿਰ ਕੋਸ਼ਿਸ਼ ਕਰੋ। ਜੇ ਤੁਸੀਂ ਸੁਰੱਖਿਅਤ ਨਹੀਂ ਹੋ, ਤਾਂ ਕਿਸੇ ਇਨਸਾਨ ਨਾਲ ਗੱਲ ਕਰੋ:",
        "ur": "میں یہاں ہوں، مگر ابھی ٹھیک سے جواب نہیں دے سکا۔ براہ کرم تھوڑی دیر میں پھر کوشش کریں۔ اگر آپ محفوظ نہیں ہیں تو کسی انسان سے بات کریں:"}