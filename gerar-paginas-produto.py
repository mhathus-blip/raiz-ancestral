#!/usr/bin/env python3
"""Gera as páginas estáticas dos 8 produtos em destaque (Fase 2).
Dados: Supabase em 2026-12-16 (fonte da verdade). Preços seguem a regra do
site: só Shopee com preço numérico exibe preço; Amazon nunca exibe."""
import json, os, html

BASE = "https://raiz-ancestral.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))

# id, slug, nome curto (busca), título H1, descrição factual (sem promessa de cura)
PRODUTOS = [
    dict(id=227, slug="acafrao-em-po-1kg", curto="Açafrão em Pó (Cúrcuma) 1kg",
         nome="Açafrão em pó (Curcuma) Não Feculado 1kg 100% puro antioxidante e anti-inflamatório Alta Qualidade",
         preco=40.00, loja="Shopee",
         img="https://cf.shopee.com.br/file/br-11134207-820mc-mscmk53efe9y75",
         link="https://s.shopee.com.br/5q9xZ9S6xK",
         desc="Açafrão em pó (cúrcuma) 100% puro, sem fécula, em pacote de 1kg para quem usa o tempero todo dia. "
              "É o ingrediente que dá a cor dourada ao arroz, a sopas, molhos e chás, e combina bem com pimenta-do-reino e gengibre. "
              "Guarde em pote bem fechado, longe da luz, para manter cor e aroma por mais tempo."),
    dict(id=421, slug="paprica-defumada-premium", curto="Páprica Defumada Premium",
         nome="Paprica Defumada Premium 100g 500g 1kg",
         preco=None, loja="Shopee",
         img="https://cf.shopee.com.br/file/br-11134207-820lm-mumhhvinf7r6ba",
         link="https://s.shopee.com.br/9AQl002OkE",
         desc="Páprica defumada premium, o tempero de pimentões vermelhos secos e defumados que dá cor e um toque de fumaça a carnes, frango, ovos e legumes assados. "
              "Está disponível em mais de um tamanho de pacote na loja — escolha o que combina com o seu uso. "
              "Um pouquinho já muda o prato: experimente na batata rústica e no feijão."),
    dict(id=415, slug="cardamomo-em-po-40g", curto="Cardamomo em Pó 40g",
         nome="Cardamomo Pó 40g Delhi Especiaria Aromática Indiana 100% Pura",
         preco=45.90, loja="Shopee",
         img="https://cf.shopee.com.br/file/br-11134207-820me-mqwfe94lpipy16",
         link="https://s.shopee.com.br/1BOTSkgFzQ",
         desc="Cardamomo em pó 100% puro, a especiaria aromática da culinária indiana, em pacote de 40g. "
              "O perfume marcante combina com café, chás, doces e pratos salgados bem temperados. "
              "Como o aroma é intenso, uma pitada costuma ser suficiente."),
    dict(id=405, slug="canela-em-po-1kg", curto="Canela em Pó 1kg",
         nome="Canela em Pó 100% Pura - 1Kg",
         preco=32.97, loja="Shopee",
         img="https://cf.shopee.com.br/file/br-11134207-820lt-mlr4ajscdts793",
         link="https://s.shopee.com.br/6L6ZbbGkOM",
         desc="Canela em pó 100% pura em pacote de 1kg, para quem usa canela com frequência em bolos, mingaus, cafés e chás. "
              "O tamanho grande sai mais em conta para cozinhas que produzem doces e para o uso diário em casa. "
              "Mantenha o pacote bem fechado para preservar o aroma."),
    dict(id=203, slug="beterraba-em-po-1kg", curto="Beterraba em Pó 1kg",
         nome="Beterraba em Pó Natural 100% Pura – 1kg | Produto Natural",
         preco=81.72, loja="Shopee",
         img="https://cf.shopee.com.br/file/sg-11134201-820ln-mnzyr6d99o9453",
         link="https://s.shopee.com.br/1LhYAS8d1X",
         desc="Beterraba em pó natural 100% pura, em pacote de 1kg, prática para misturar em sucos, vitaminas e receitas. "
              "É uma forma simples de incluir a beterraba na rotina sem precisar cozinhar e bater a raiz toda vez. "
              "A cor intensa também funciona como corante natural em massas e cremes."),
    dict(id=98, slug="pasta-de-amendoim-480g", curto="Pasta de Amendoim 480g",
         nome="Pasta de Amendoim 480g Cremosa Integral 100% Natural Sem Açúcar Ideal para Lanches e Receitas",
         preco=28.90, loja="Shopee",
         img="https://cf.shopee.com.br/file/br-11134207-820m3-msni5az4zeh30c",
         link="https://s.shopee.com.br/1qdiQd5YiT",
         desc="Pasta de amendoim cremosa e integral, 100% natural e sem açúcar, em pote de 480g. "
              "Combina com torradas, frutas, vitaminas e receitas de doces caseiros. "
              "Se o óleo natural subir à superfície, é só misturar antes de usar."),
    dict(id=88, slug="kit-palha-italiana-zero-acucar", curto="Kit 3 Palha Italiana de Ninho Zero Açúcar",
         nome="KIT 3 Palha Italiana de Ninho ZERO Adição de Açúcar - 80g",
         preco=None, loja="Shopee",
         img="https://cf.shopee.com.br/file/sg-11134201-8260q-mjyh1l7f0q9wa6",
         link="https://s.shopee.com.br/1LhRq0iBnF",
         desc="Kit com 3 palhas italianas de leite ninho sem adição de açúcar, em unidades de 80g. "
              "Uma opção de docinho para quem quer reduzir o açúcar sem abrir mão da sobremesa. "
              "Confira as opções e o preço atual direto na loja parceira."),
    dict(id=5, slug="couve-desidratada-em-po-200g", curto="Couve Desidratada em Pó 200g",
         nome="Couve desidratada em pó farinha 200gr",
         preco=None, loja="Amazon",  # Amazon: preço nunca exibido (regra do site)
         img="https://m.media-amazon.com/images/I/61pM5UVb7VL._AC_SL1254_.jpg",
         link="https://link.amazon/B05E4TAda",
         desc="Couve desidratada em pó (farinha de couve) em pacote de 200g, prática para o dia a dia. "
              "É só misturar uma colher em sucos verdes, sopas, omeletes e massas para incluir a folha na rotina sem desperdício. "
              "Guarde em local seco e bem fechado depois de abrir."),
]

CSS = """
:root{--forest:#213f2b;--forest2:#345b39;--cream:#f8f3e8;--sand:#eae0cd;--gold:#c28d48;--ink:#28352a;--muted:#6b6e60}
*{box-sizing:border-box}body{margin:0;background:var(--cream);color:var(--ink);font-family:Inter,Arial,Helvetica,sans-serif;line-height:1.6}
a{color:inherit}a:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.wrap{width:min(960px,calc(100% - 36px));margin:auto}
header{background:#1f3b29;color:#f8f1df;padding:18px 0}
header .wrap{display:flex;align-items:center;gap:14px}
header img{width:52px;height:52px;border-radius:50%;background:#fff}
.brand{font-family:Fraunces,Georgia,serif;font-size:26px;font-weight:700;text-decoration:none;line-height:1.1}
.brand small{display:block;font-family:Inter,Arial,sans-serif;font-size:11px;font-weight:600;letter-spacing:1.5px;text-transform:uppercase;color:#d9c9a3}
nav.trilha{font-size:13px;color:var(--muted);margin:22px 0 6px}
nav.trilha a{color:var(--forest2);font-weight:600;text-decoration:none}
main{padding-bottom:56px}
.card{background:#fffcf5;border:1px solid #e8dfd0;border-radius:20px;padding:26px;margin-top:14px;box-shadow:0 10px 30px rgba(33,63,43,.08)}
.grid{display:grid;grid-template-columns:1fr 1.1fr;gap:30px;align-items:start}
.foto{width:100%;border-radius:14px;border:1px solid #e8dfd0;background:#fff}
.loja{display:inline-block;background:var(--sand);color:var(--forest);font-size:12px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:999px}
h1{font-family:Fraunces,Georgia,serif;color:var(--forest);font-size:clamp(26px,4.5vw,38px);line-height:1.15;margin:12px 0 6px}
.nome-loja{color:var(--muted);font-size:14px;margin:0 0 14px}
.preco{font-size:30px;font-weight:800;color:var(--forest);margin:14px 0 2px}
.preco-nota{color:var(--muted);font-size:13px;margin:0 0 16px}
.sem-preco{font-size:19px;font-weight:700;color:var(--forest);margin:14px 0 16px}
.botao{display:inline-block;background:linear-gradient(180deg,#2e6b3e,#213f2b);color:#fff;font-weight:800;text-decoration:none;padding:15px 26px;border-radius:999px;border:1px solid #173d2b;box-shadow:0 6px 16px rgba(33,63,43,.25)}
.botao:hover{filter:brightness(1.08)}
.aviso{background:#f3ecd9;border:1px solid #e0d2ae;border-radius:14px;padding:14px 18px;font-size:14px;margin-top:22px}
h2{font-family:Fraunces,Georgia,serif;color:var(--forest);font-size:24px;margin:38px 0 12px}
.relacionados{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px}
.relacionados a{background:#fffcf5;border:1px solid #e8dfd0;border-radius:14px;padding:14px;text-decoration:none;font-weight:700;color:var(--forest)}
.relacionados a:hover{border-color:var(--gold)}
.relacionados span{display:block;font-weight:600;color:var(--muted);font-size:13px;margin-top:4px}
.voltar{display:inline-block;margin-top:34px;font-weight:800;color:var(--forest2);text-decoration:none}
footer{background:#1f3b29;color:#e8e5d7;padding:30px 0 24px;font-size:14px}
footer a{color:#f8f1df}
@media(max-width:700px){.grid{grid-template-columns:1fr}.card{padding:18px}}
"""

def brl(v):
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def pagina(p, todos):
    url = f"{BASE}/produto/{p['slug']}/"
    titulo = f"{p['curto']} — Raiz Ancestral"
    meta = (p['desc'].split('. ')[0] + '.')[:155]
    exibe_preco = p['loja'] == 'Shopee' and isinstance(p['preco'], (int, float))
    if exibe_preco:
        preco_html = (f'<p class="preco">{brl(p["preco"])}</p>'
                      f'<p class="preco-nota">Preço de referência na {p["loja"]} — confirme o valor atual na loja parceira.</p>')
        botao_txt = f"Ver na {p['loja']} ↗"
    else:
        preco_html = '<p class="sem-preco">Preço e opções na loja</p>'
        botao_txt = "Ver opções e preço na loja ↗"
    ld = {
        "@context": "https://schema.org", "@type": "Product",
        "name": p['curto'], "description": p['desc'], "image": p['img'],
        "category": "Alimentos & Suplementos",
        "brand": {"@type": "Brand", "name": "Raiz Ancestral"},
    }
    if exibe_preco:
        ld["offers"] = {"@type": "Offer", "url": p['link'], "priceCurrency": "BRL",
                        "price": f"{p['preco']:.2f}", "availability": "https://schema.org/InStock"}
    rel = [q for q in todos if q['id'] != p['id']][:4]
    rel_html = "\n".join(
        f'      <a href="/produto/{q["slug"]}/">{html.escape(q["curto"])}<span>Ver página do produto</span></a>'
        for q in rel)
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="description" content="{html.escape(meta, quote=True)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta name="theme-color" content="#173d2b">
<meta property="og:type" content="product">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Raiz Ancestral">
<meta property="og:title" content="{html.escape(titulo, quote=True)}">
<meta property="og:description" content="{html.escape(meta, quote=True)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{p['img']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(titulo, quote=True)}">
<meta name="twitter:description" content="{html.escape(meta, quote=True)}">
<meta name="twitter:image" content="{p['img']}">
<link rel="icon" type="image/svg+xml" href="/assets/favicon-raiz-ancestral-otimizado.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&amp;family=Inter:wght@400;600;700;800&amp;display=swap">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="wrap">
    <img src="/assets/logo-raiz-ancestral-otimizado.svg" alt="Logo da Raiz Ancestral" width="52" height="52">
    <a class="brand" href="/">Raiz Ancestral<small>Temperos, chás e produtos naturais</small></a>
  </div>
</header>
<main class="wrap">
  <nav class="trilha" aria-label="Trilha de navegação"><a href="/">Início</a> › <a href="/#catalogo">Produtos</a> › {html.escape(p['curto'])}</nav>
  <article class="card">
    <div class="grid">
      <img class="foto" src="{p['img']}" alt="{html.escape(p['curto'], quote=True)}" width="640" height="640" loading="eager" decoding="async" referrerpolicy="no-referrer">
      <div>
        <span class="loja">{p['loja']}</span>
        <h1>{html.escape(p['curto'])}</h1>
        <p class="nome-loja">{html.escape(p['nome'])}</p>
        <p>{html.escape(p['desc'])}</p>
        {preco_html}
        <a class="botao" href="{p['link']}" target="_blank" rel="sponsored noopener noreferrer">{botao_txt}</a>
        <div class="aviso"><strong>Como funciona:</strong> a Raiz Ancestral não vende diretamente. Ao clicar, você vai para a loja parceira ({p['loja']}), onde a compra é feita com a segurança dela. Este é um link de afiliado: podemos receber comissão por compras qualificadas, sem custo adicional para você.</div>
      </div>
    </div>
  </article>
  <h2>Outros produtos em destaque</h2>
  <div class="relacionados">
{rel_html}
  </div>
  <a class="voltar" href="/#catalogo">← Voltar ao catálogo completo</a>
</main>
<footer>
  <div class="wrap">
    <p>🌿 <a href="/">Raiz Ancestral</a> — temperos, chás e produtos naturais selecionados em lojas parceiras.</p>
    <p>Este site contém links de afiliados. Podemos receber comissão por compras qualificadas, sem custo adicional para você.</p>
  </div>
</footer>
</body>
</html>
"""

for p in PRODUTOS:
    d = os.path.join(ROOT, "produto", p['slug'])
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, "index.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(pagina(p, PRODUTOS))
    print(p['slug'], os.path.getsize(path), "bytes")

urls = [BASE + "/"] + [f"{BASE}/produto/{p['slug']}/" for p in PRODUTOS]
sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
sitemap += "".join(f"  <url>\n    <loc>{u}</loc>\n  </url>\n" for u in urls)
sitemap += "</urlset>\n"
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap)
print("sitemap.xml", len(urls), "URLs")
