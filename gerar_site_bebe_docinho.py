
import base64
import os

# Configurações principais
NOME_SITE = "Bebê Docinho"
WHATSAPP = "5511991458614"
CORES = {
    "fundo": "#fffaf9",
    "topo": "#ffe6eb",
    "texto": "#d45b7a"
}

# Encontra todas as imagens na pasta atual
imagens = [f for f in os.listdir('.') if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

if not imagens:
    print("Nenhuma imagem encontrada na pasta!")
    exit()

produtos_html = ""

for img in imagens:
    with open(img, "rb") as image_file:
        base64_data = base64.b64encode(image_file.read()).decode('utf-8')
    preco = "R$ 50,00"
    if "body" in img.lower():
        preco = "R$ 25,00"
        nome = "Body"
    elif "macaquinho" in img.lower():
        preco = "R$ 35,00"
        nome = "Macaquinho"
    elif "macac" in img.lower():
        preco = "R$ 50,00"
        nome = "Macacão"
    elif "vest" in img.lower():
        preco = "R$ 50,00"
        nome = "Vestido"
    else:
        nome = "Produto Bebê"

    produtos_html += f'''
    <div class="produto">
      <img src="data:image/jpeg;base64,{base64_data}" alt="{nome}">
      <h3>{nome}</h3>
      <p>{preco}</p>
      <a href="https://wa.me/{WHATSAPP}?text=Olá,+vi+os+{nome.lower()}s+na+loja+{NOME_SITE.replace(' ', '+')}+e+quero+fazer+meu+pedido+💖" target="_blank">
        <button class="btn">Comprar pelo WhatsApp</button>
      </a>
    </div>
    '''

html_code = f'''<!DOCTYPE html>
<html lang="pt-br">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{NOME_SITE} - Roupinhas cheias de amor</title>
  <style>
    body {{
      font-family: 'Poppins', sans-serif;
      margin: 0;
      background-color: {CORES['fundo']};
      color: #444;
    }}
    header {{
      background-color: {CORES['topo']};
      color: {CORES['texto']};
      text-align: center;
      padding: 1.5rem;
      font-size: 2rem;
      font-weight: bold;
    }}
    .container {{
      padding: 2rem;
      text-align: center;
    }}
    .produtos {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 1.5rem;
    }}
    .produto {{
      background-color: #fff;
      border-radius: 15px;
      box-shadow: 0 3px 10px rgba(0,0,0,0.08);
      padding: 1rem;
      transition: transform 0.3s;
    }}
    .produto:hover {{ transform: scale(1.03); }}
    .produto img {{
      width: 100%;
      height: 240px;
      object-fit: cover;
      border-radius: 10px;
    }}
    .produto h3 {{ color: {CORES['texto']}; margin: 0.8rem 0 0.3rem; }}
    .produto p {{ font-weight: bold; }}
    .btn {{
      background-color: #ffd0d9;
      color: {CORES['texto']};
      border: none;
      padding: 0.6rem 1.2rem;
      border-radius: 25px;
      cursor: pointer;
      margin-top: 0.5rem;
      font-weight: bold;
    }}
    .btn:hover {{ background-color: #ffb6c1; }}
    footer {{
      text-align: center;
      background-color: {CORES['topo']};
      padding: 1rem;
      color: {CORES['texto']};
      margin-top: 3rem;
      font-size: 0.9rem;
    }}
  </style>
</head>
<body>
  <header>{NOME_SITE}</header>
  <section class="container">
    <h2>Roupinhas confortáveis e cheias de amor 💖</h2>
    <div class="produtos">
      {produtos_html}
    </div>
  </section>
  <footer>© 2025 {NOME_SITE} - Todos os direitos reservados</footer>
</body>
</html>'''

with open("bebe-docinho-completo.html", "w", encoding="utf-8") as f:
    f.write(html_code)

print("✅ Site gerado com sucesso! Abra o arquivo 'bebe-docinho-completo.html' para ver o resultado.")
