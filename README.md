# História
Jogo individual de adivinhação de palavras, baseado na mecânica de Ciências Humanas. Quatro temas, 20 desafios por tema, total de 80. A ordem é sorteada sem repetição a cada partida. Não usa Firebase, login, API externa ou multiplayer.

## Publicação
Extraia o ZIP e envie os arquivos da raiz ao novo repositório. No GitHub, Settings > Pages > Deploy from a branch > main > / (root). Após a primeira abertura online e instalação do service worker, o jogo funciona offline enquanto os dados do site permanecerem no navegador. Também pode ser aberto diretamente pelo index.html no computador sem servidor, usando a cópia local da base.

## Base JSON
Edite database.json. Cada objeto em themes possui name e items. Cada item possui answer (resposta), clue (contexto) e aliases (grafias adicionais, lista). Os cards do lobby e totais são gerados automaticamente. Após editar, execute `python3 sync-database.py` para sincronizar a cópia utilizada por abertura direta sem servidor. Para garantir atualização da versão offline, altere o identificador CACHE em sw.js ao publicar uma nova versão.

## Regras
Letras iniciais reveladas aleatoriamente: 1 para até 4 letras, 2 para 5–7, 3 para 8–10, 4 para 11 ou mais. Até quatro dicas adicionais por palavra, mantendo ao menos uma letra oculta. Respostas incorretas, pular e revelar contam como erros. Acentos e caixa não interferem. Aproveitamento = acertos / (acertos + erros). Respostas corretas avançam automaticamente; respostas reveladas aguardam o botão Próxima palavra. Cada partida contém todos os itens do tema escolhido, sem repetição. A partida não é salva ao recarregar a página.
