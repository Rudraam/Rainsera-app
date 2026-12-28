import 'package:material_ui/material_ui.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:rainsera/main.dart';

void main() {
  testWidgets('shows exactly what was typed', (tester) async {
    await tester.pumpWidget(const RainseraApp());
    await tester.enterText(find.byType(TextField), 'ਅੱਜ ਬਹੁਤ ਥੱਕ ਗਿਆ ਹਾਂ');
    await tester.pump();
    expect(
      find.text('The app received:\nਅੱਜ ਬਹੁਤ ਥੱਕ ਗਿਆ ਹਾਂ'),
      findsOneWidget,
    );
  });
}
