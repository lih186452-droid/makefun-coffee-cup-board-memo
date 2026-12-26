import ast
from pathlib import Path

line = "Hey, 3:04 PM check-in: you've sipped dry air from me four times since 2:15 and just typed \"teh\" in a board memo. Pour dark roast now or we both get fired."
tree = ast.parse((Path(__file__).parent / 'main.py').read_text(encoding='utf-8'))
source_line = next(node.value.value for node in tree.body if isinstance(node, ast.Assign) and any(isinstance(target, ast.Name) and target.id == 'line' for target in node.targets))
assert source_line == line
assert len(line) <= 160
print('OK')
