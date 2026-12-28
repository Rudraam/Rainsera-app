import 'package:material_ui/material_ui.dart';

void main() => runApp(const RainseraApp());

const page = Color(0xFFF4E0AE);
const sheet = Color(0xFFFBF1D6);
const ink = Color(0xFF33200F);

bool isUrdu(String s) => RegExp(r'[\u0600-\u06FF]').hasMatch(s);

TextStyle verseStyle(String s, double size) => TextStyle(
      fontFamily: 'Alegreya',
      fontFamilyFallback: const ['Gurmukhi', 'Devanagari', 'Nastaliq'],
      fontSize: size,
      height: isUrdu(s) ? 2.2 : 1.6,
      color: ink,
    );

class RainseraApp extends StatelessWidget {
  const RainseraApp({super.key});

  @override
  Widget build(BuildContext context) => MaterialApp(
        title: 'Rainsera',
        debugShowCheckedModeBanner: false,
        theme: ThemeData(
          colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF8A5A1C)),
          scaffoldBackgroundColor: page,
        ),
        home: const TypingTest(),
      );
}

class TypingTest extends StatefulWidget {
  const TypingTest({super.key});

  @override
  State<TypingTest> createState() => _TypingTestState();
}

class _TypingTestState extends State<TypingTest> {
  final _text = TextEditingController();

  static const _verses = [
    'Hope is the thing with feathers\nThat perches in the soul',
    'ਬੰਦਾ ਹਾਂ ਆਖ਼ਿਰ, ਫ਼ਰਿਸ਼ਤਾ ਤੇ ਨਹੀਂ,\nਥਕ ਗਿਆਂ ਬੇਅੰਤ ਮਜ਼ਲਾਂ ਮਾਰ ਕੇ।',
    'रहिमन धागा प्रेम का, मत तोड़ो चटकाय।\nटूटे से फिर ना जुड़े, जुड़े गाँठ परि जाय॥',
    'رنج سے خوگر ہوا انساں تو مٹ جاتا ہے رنج\nمشکلیں مجھ پر پڑیں اتنی کہ آساں ہو گئیں',
  ];

  @override
  void dispose() {
    _text.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => Scaffold(
        body: SafeArea(
          child: Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 680),
              child: ListView(
                padding: const EdgeInsets.all(24),
                children: [
                  Text('Rainsera',
                      style: verseStyle('', 40)
                          .copyWith(fontWeight: FontWeight.w700)),
                  const SizedBox(height: 16),
                  ValueListenableBuilder<TextEditingValue>(
                    valueListenable: _text,
                    builder: (context, value, _) {
                      final direction = isUrdu(value.text)
                          ? TextDirection.rtl
                          : TextDirection.ltr;
                      return Column(
                        crossAxisAlignment: CrossAxisAlignment.stretch,
                        children: [
                          TextField(
                            controller: _text,
                            minLines: 2,
                            maxLines: 6,
                            textDirection: direction,
                            style: verseStyle(value.text, 20),
                            decoration: const InputDecoration(
                              labelText: 'Write about your day',
                              filled: true,
                              fillColor: sheet,
                              border: OutlineInputBorder(),
                            ),
                          ),
                          const SizedBox(height: 16),
                          SelectableText(
                            'The app received:\n${value.text}',
                            textDirection: direction,
                            style: verseStyle(value.text, 20),
                          ),
                        ],
                      );
                    },
                  ),
                  for (final verse in _verses)
                    Padding(
                      padding: const EdgeInsets.only(top: 32),
                      child: SelectableText(
                        verse,
                        textAlign: TextAlign.center,
                        textDirection: isUrdu(verse)
                            ? TextDirection.rtl
                            : TextDirection.ltr,
                        style: verseStyle(verse, 24),
                      ),
                    ),
                ],
              ),
            ),
          ),
        ),
      );
}