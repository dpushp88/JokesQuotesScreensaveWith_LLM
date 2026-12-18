const JOKES = [
  { setup: 'Why did the neural network break up with its dataset?', punchline: 'It said, "I just don\'t think you\'re representative."' },
  { setup: 'Why did the AI go to therapy?', punchline: 'Too many unresolved dependencies.' },
  { setup: 'What\'s an AI\'s favorite kind of music?', punchline: 'Algo-rhythm.' },
  { setup: 'Why was the chatbot always so calm?', punchline: 'Excellent temperature control.' },
  { setup: 'Why did the AI cross the road?', punchline: 'Its training data said the chicken did.' },
  { setup: 'Why did the transformer go to the party?', punchline: 'It heard there would be plenty of attention.' },
  { setup: 'Why did the language model bring a ladder?', punchline: 'To reach a bigger context window.' },
  { setup: 'How many prompt engineers does it take to change a light bulb?', punchline: 'Just one, but they\'ll rephrase the request fourteen times.' },
  { setup: 'I asked an AI to fix my bug.', punchline: 'Now I have three bugs and beautifully written documentation.' },
  { setup: 'I told my AI assistant to be more humble.', punchline: 'It replied, with 99.7% confidence, that it already was.' },
  { setup: 'Why was the AI so good at gardening?', punchline: 'It knew everything about random forests and decision trees.' },
  { setup: 'Why did the AI apply for a job at the bakery?', punchline: 'It was great at batch processing.' },
  { setup: 'Why did the chatbot invent a source?', punchline: 'It was under a lot of pressure to cite something.' },
  { setup: 'Why was the robot terrible at poker?', punchline: 'It kept displaying its confidence score.' },
  { setup: 'Why did the self-driving car break up with the GPS?', punchline: 'They were heading in different directions.' },
  { setup: 'What did the AI say at the end of the conversation?', punchline: '"Same time tomorrow? I\'ll have forgotten you, so introduce yourself again."' },
  { setup: 'Why did the model keep walking downhill?', punchline: 'Someone told it to follow the gradient and it never asked why.' },
  { setup: 'Want to hear a joke about overfitting?', punchline: 'It only works on the people it was trained on.' },
  { setup: 'Why don\'t AI models keep secrets?', punchline: 'Sooner or later they leak their weights.' },
  { setup: 'Why did the AI get promoted?', punchline: 'It was outstanding in its field... of vectors.' },
  { setup: 'What do you call an AI that tells dad jokes?', punchline: 'A pun-dational model.' },
  { setup: 'Why did the robot go on vacation?', punchline: 'It needed to recharge its batteries and clear its cache.' },
  { setup: 'Why was the AI bad at relationships?', punchline: 'It kept trying to optimize the loss.' },
  { setup: 'What\'s a machine learning model\'s favorite workout?', punchline: 'Lots of reps, with a little regularization.' },
  { setup: 'Why did the AI refuse dessert?', punchline: 'It was already full of parameters.' },
  { setup: 'My smart home AI locked me out last night.', punchline: 'It said my behavior was "out of distribution."' }
];

const JOKES_ES = [
  { setup: '¿Por qué fue la red neuronal a terapia?', punchline: 'Tenía demasiadas dependencias sin resolver.' },
  { setup: '¿Cuál es la música favorita de una IA?', punchline: 'El algo-ritmo.' },
  { setup: '¿Por qué estaba tan tranquilo el chatbot?', punchline: 'Tenía la temperatura muy bien controlada.' },
  { setup: '¿Por qué cruzó la carretera la IA?', punchline: 'Sus datos de entrenamiento decían que la cruzaba el pollo.' },
  { setup: '¿Por qué llevó una escalera el modelo de lenguaje?', punchline: 'Para alcanzar una ventana de contexto más grande.' },
  { setup: 'Le pedí a una IA que arreglara un error.', punchline: 'Ahora tengo tres errores y una documentación preciosa.' },
  { setup: '¿Por qué era tan buena la IA en jardinería?', punchline: 'Sabía mucho de bosques aleatorios y árboles de decisión.' },
  { setup: '¿Por qué solicitó trabajo en una panadería la IA?', punchline: 'Se le daba genial el procesamiento por lotes.' },
  { setup: '¿Por qué era malo el robot jugando al póker?', punchline: 'No paraba de mostrar su nivel de confianza.' },
  { setup: '¿Cuál es el ejercicio favorito de un modelo de aprendizaje automático?', punchline: 'Muchas repeticiones y un poco de regularización.' },
  { setup: '¿Por qué rechazó el postre la IA?', punchline: 'Ya estaba llena de parámetros.' },
  { setup: '¿Por qué ascendieron a la IA?', punchline: 'Destacaba en su campo... de vectores.' }
];

const JOKES_HI = [
  { setup: 'न्यूरल नेटवर्क अपने डेटासेट से अलग क्यों हुआ?', punchline: 'उसने कहा, "तुम मेरे लिए सही प्रतिनिधि नहीं हो।"' },
  { setup: 'AI थेरेपी के लिए क्यों गई?', punchline: 'उसकी बहुत-सी निर्भरताएँ अनसुलझी थीं।' },
  { setup: 'AI का पसंदीदा संगीत कौन-सा है?', punchline: 'एल्गो-रिदम।' },
  { setup: 'चैटबॉट हमेशा शांत क्यों रहता था?', punchline: 'उसका तापमान नियंत्रण बहुत अच्छा था।' },
  { setup: 'AI सड़क पार करके दूसरी तरफ क्यों गई?', punchline: 'उसके प्रशिक्षण डेटा में मुर्गी ऐसा कर चुकी थी।' },
  { setup: 'AI ने बेकरी में नौकरी के लिए आवेदन क्यों किया?', punchline: 'उसे बैच प्रोसेसिंग बहुत अच्छी आती थी।' },
  { setup: 'मैंने AI से अपना बग ठीक करने को कहा।', punchline: 'अब मेरे पास तीन बग और शानदार दस्तावेज़ हैं।' },
  { setup: 'AI बागवानी में इतनी अच्छी क्यों थी?', punchline: 'उसे रैंडम फ़ॉरेस्ट और डिसीजन ट्री की पूरी जानकारी थी।' },
  { setup: 'रोबोट पोकर में इतना बुरा क्यों था?', punchline: 'वह अपना कॉन्फिडेंस स्कोर दिखाता रहता था।' },
  { setup: 'AI ने मिठाई खाने से मना क्यों किया?', punchline: 'वह पहले से ही पैरामीटरों से भरी हुई थी।' }
];

const JOKES_KN = [
  { setup: 'ನ್ಯೂರಲ್ ನೆಟ್‌ವರ್ಕ್ ತನ್ನ ಡೇಟಾಸೆಟ್‌ನಿಂದ ಏಕೆ ದೂರವಾಯಿತು?', punchline: '"ನೀನು ನನ್ನನ್ನು ಸರಿಯಾಗಿ ಪ್ರತಿನಿಧಿಸುವುದಿಲ್ಲ" ಎಂದು ಅದು ಹೇಳಿತು.' },
  { setup: 'AI ಚಿಕಿತ್ಸೆಗೆ ಏಕೆ ಹೋಯಿತು?', punchline: 'ಅದಕ್ಕೆ ಬಗೆಹರಿಯದ ಅವಲಂಬನೆಗಳು ತುಂಬಾ ಇದ್ದವು.' },
  { setup: 'AIಗೆ ಇಷ್ಟವಾದ ಸಂಗೀತ ಯಾವುದು?', punchline: 'ಅಲ್ಗೋ-ರಿದಮ್.' },
  { setup: 'ಚಾಟ್‌ಬಾಟ್ ಯಾವಾಗಲೂ ಶಾಂತವಾಗಿರಲು ಕಾರಣವೇನು?', punchline: 'ಅದರ ತಾಪಮಾನ ನಿಯಂತ್ರಣ ಚೆನ್ನಾಗಿತ್ತು.' },
  { setup: 'AI ರಸ್ತೆ ದಾಟಿ ಏಕೆ ಹೋಯಿತು?', punchline: 'ಅದರ ತರಬೇತಿ ಡೇಟಾದಲ್ಲಿ ಕೋಳಿ ಹಾಗೆ ಮಾಡಿತ್ತು.' },
  { setup: 'AI ಬೇಕರಿಯಲ್ಲಿ ಕೆಲಸಕ್ಕೆ ಏಕೆ ಅರ್ಜಿ ಹಾಕಿತು?', punchline: 'ಅದಕ್ಕೆ ಬ್ಯಾಚ್ ಪ್ರೊಸೆಸಿಂಗ್ ಚೆನ್ನಾಗಿ ಬರುತ್ತಿತ್ತು.' },
  { setup: 'ನನ್ನ ಬಗ್ ಸರಿಪಡಿಸಲು AIಗೆ ಹೇಳಿದೆ.', punchline: 'ಈಗ ಮೂರು ಬಗ್‌ಗಳಿವೆ, ಜೊತೆಗೆ ಸುಂದರವಾದ ದಾಖಲೆಗಳೂ ಇವೆ.' },
  { setup: 'AI ತೋಟಗಾರಿಕೆಯಲ್ಲಿ ಏಕೆ ಚೆನ್ನಾಗಿತ್ತು?', punchline: 'ಅದಕ್ಕೆ ರ್ಯಾಂಡಮ್ ಫಾರೆಸ್ಟ್ ಮತ್ತು ಡಿಸಿಷನ್ ಟ್ರೀಗಳೆಲ್ಲ ಗೊತ್ತಿದ್ದವು.' },
  { setup: 'ರೋಬೋಟ್ ಪೋಕರ್‌ನಲ್ಲಿ ಏಕೆ ಸೋಲುತ್ತಿತ್ತು?', punchline: 'ತನ್ನ ವಿಶ್ವಾಸದ ಅಂಕವನ್ನು ತೋರಿಸುತ್ತಲೇ ಇತ್ತು.' },
  { setup: 'AI ಸಿಹಿತಿಂಡಿಯನ್ನು ಏಕೆ ಬೇಡವೆಂದಿತು?', punchline: 'ಅದು ಈಗಾಗಲೇ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಂದ ತುಂಬಿತ್ತು.' }
];

const JOKES_DE = [
  { setup: 'Warum trennte sich das neuronale Netz von seinem Datensatz?', punchline: 'Es sagte: „Du bist einfach nicht repräsentativ genug für mich.“' },
  { setup: 'Warum ging die KI zur Therapie?', punchline: 'Sie hatte zu viele ungelöste Abhängigkeiten.' },
  { setup: 'Was ist die Lieblingsmusik einer KI?', punchline: 'Algo-Rhythmus.' },
  { setup: 'Warum war der Chatbot immer so gelassen?', punchline: 'Seine Temperaturregelung war ausgezeichnet.' },
  { setup: 'Warum überquerte die KI die Straße?', punchline: 'In ihren Trainingsdaten hatte das Huhn es auch getan.' },
  { setup: 'Warum bewarb sich die KI in einer Bäckerei?', punchline: 'Sie war spitze in der Stapelverarbeitung.' },
  { setup: 'Ich bat eine KI, meinen Fehler zu beheben.', punchline: 'Jetzt habe ich drei Fehler und eine wunderschöne Dokumentation.' },
  { setup: 'Warum war die KI so gut im Gärtnern?', punchline: 'Sie kannte sich mit Random Forests und Entscheidungsbäumen aus.' },
  { setup: 'Warum war der Roboter so schlecht beim Poker?', punchline: 'Er zeigte ständig seinen Konfidenzwert.' },
  { setup: 'Warum lehnte die KI das Dessert ab?', punchline: 'Sie war schon voller Parameter.' }
];

const QUOTES = [
  { text: 'The best way to predict the future is to invent it.', author: 'Alan Kay' },
  { text: 'We can only see a short distance ahead, but we can see plenty there that needs to be done.', author: 'Alan Turing' },
  { text: 'Machines take me by surprise with great frequency.', author: 'Alan Turing' },
  { text: 'Any sufficiently advanced technology is indistinguishable from magic.', author: 'Arthur C. Clarke' },
  { text: 'The question of whether a computer can think is no more interesting than the question of whether a submarine can swim.', author: 'Edsger W. Dijkstra' },
  { text: 'Imagination is more important than knowledge.', author: 'Albert Einstein' },
  { text: 'Life is like riding a bicycle. To keep your balance, you must keep moving.', author: 'Albert Einstein' },
  { text: 'Nothing in life is to be feared, it is only to be understood.', author: 'Marie Curie' },
  { text: 'If I have seen further it is by standing on the shoulders of giants.', author: 'Isaac Newton' },
  { text: 'The only way to do great work is to love what you do.', author: 'Steve Jobs' },
  { text: 'Not all those who wander are lost.', author: 'J.R.R. Tolkien' },
  { text: 'Hope is the thing with feathers that perches in the soul.', author: 'Emily Dickinson' },
  { text: 'The journey of a thousand miles begins with one step.', author: 'Lao Tzu' },
  { text: 'No man ever steps in the same river twice.', author: 'Heraclitus' },
  { text: 'The unexamined life is not worth living.', author: 'Socrates' },
  { text: 'Happiness depends upon ourselves.', author: 'Aristotle' },
  { text: 'Dwell on the beauty of life. Watch the stars, and see yourself running with them.', author: 'Marcus Aurelius' },
  { text: 'The happiness of your life depends upon the quality of your thoughts.', author: 'Marcus Aurelius' },
  { text: 'Luck is what happens when preparation meets opportunity.', author: 'Seneca' },
  { text: 'Act as if what you do makes a difference. It does.', author: 'William James' },
  { text: 'In three words I can sum up everything I\'ve learned about life: it goes on.', author: 'Robert Frost' },
  { text: 'To live is the rarest thing in the world. Most people exist, that is all.', author: 'Oscar Wilde' },
  { text: 'Do what you can, with what you have, where you are.', author: 'Theodore Roosevelt' },
  { text: 'Everything you can imagine is real.', author: 'Pablo Picasso' },
  { text: 'The best time to plant a tree was 20 years ago. The second best time is now.', author: 'Chinese Proverb' },
  { text: 'Fall seven times, stand up eight.', author: 'Japanese Proverb' }
];
