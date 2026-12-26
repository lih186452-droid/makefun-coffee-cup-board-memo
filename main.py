from pathlib import Path

line = "Hey, 3:04 PM check-in: you've sipped dry air from me four times since 2:15 and just typed \"teh\" in a board memo. Pour dark roast now or we both get fired."
limit = 160
assert len(line) <= limit
output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(line + '\n', encoding='utf-8')
