"""Execute após alterar database.json para atualizar a cópia para abertura local."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent
data = json.loads((root / 'database.json').read_text(encoding='utf-8'))
(root / 'database-offline.js').write_text('/* Gerado a partir de database.json. */\nwindow.HISTORY_DATABASE = '+json.dumps(data, ensure_ascii=False, indent=2)+';\n', encoding='utf-8')
