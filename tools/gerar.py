"""Gera as páginas de projetos e a página de preços a partir de tools/projetos.py.
Uso (na pasta do site):  python tools/gerar.py
Para um projeto ganhar o botão "Testar ao vivo": ative o GitHub Pages dele, preencha demo= em projetos.py e rode de novo."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from projetos import PROJETOS, FAIXAS
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZAP = "5512992498702"
e = lambda t: html.escape(str(t), quote=True)
from urllib.parse import quote

def capa(p):
    if p.get("capa"): return p["capa"]
    return f"img/projetos/{p['slug']}/capa.jpg" if os.path.exists(os.path.join(RAIZ, "img", "projetos", p["slug"], "capa.jpg")) else None
def prints(p):
    pasta = os.path.join(RAIZ, "img", "projetos", p["slug"])
    return [f"img/projetos/{p['slug']}/{i}.jpg" for i in range(1, 4) if os.path.exists(os.path.join(pasta, f"{i}.jpg"))]
def zap(texto): return f"https://wa.me/{ZAP}?text={quote(texto)}"

def cabecalho(pre):
    return f'''  <header class="topo" id="topo">
    <div class="container topo__in">
      <a class="marca" href="{pre}index.html" aria-label="Luis Dev, início">
        <img src="{pre}img/logo.svg" alt="" width="40" height="40">
        <span>LUIS <b>DEV</b></span>
      </a>
      <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu"><span></span><span></span><span></span></button>
      <nav class="menu" id="menu" aria-label="Principal">
        <a href="{pre}index.html#servicos">Serviços</a>
        <a href="{pre}projetos/index.html">Projetos</a>
        <a href="{pre}servicos.html">Preços</a>
        <a href="{pre}index.html#processo">Como funciona</a>
        <a href="{pre}index.html#contato" class="btn btn--sm">Orçamento</a>
      </nav>
    </div>
  </header>'''
def rodape(pre):
    return f'''  <footer class="rodape">
    <div class="container rodape__in">
      <span>© <span id="ano">2026</span> Luis Dev · Sistemas sob medida</span>
      <span class="rodape__links"><a href="{pre}projetos/index.html">Projetos</a> <a href="{pre}servicos.html">Preços</a> <a href="https://github.com/LuisDev171" target="_blank" rel="noopener noreferrer">GitHub</a></span>
    </div>
  </footer>
  <a class="zap-flutuante" href="https://wa.me/{ZAP}" target="_blank" rel="noopener noreferrer" aria-label="Chamar no WhatsApp"><svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.4z"/><path d="M9 9.5c.3 2.7 2.8 5.2 5.5 5.5l1.2-1.3-2.2-1.1-.8.7a4 4 0 0 1-2-2l.7-.8-1.1-2.2z"/></svg></a>
  <script src="{pre}js/main.js"></script>'''
def pagina(pre, titulo, desc, corpo, og=None):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(titulo)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#0A0712">
  <meta property="og:title" content="{e(titulo)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{pre}{og or 'img/logo.png'}">
  <link rel="icon" type="image/png" href="{pre}img/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{pre}css/style.css">
</head>
<body>
  <a class="skip" href="#conteudo">Pular para o conteúdo</a>
{cabecalho(pre)}
  <main id="conteudo">
{corpo}
  </main>
{rodape(pre)}
</body>
</html>
'''

def card(p, pre):
    c = capa(p)
    img = f'<img src="{pre}{c}" alt="Telas do app {e(p["nome"])}" width="1500" height="900" loading="lazy">' if c else f'<div class="proj__py" aria-hidden="true">{p.get("emoji","🛠️")}</div>'
    st = ' <span class="estado estado--plan">Planejado</span>' if p["status"] == "Planejado" else (' <span class="estado estado--dev">Em desenvolvimento</span>' if p["status"] == "Em desenvolvimento" else (' <span class="estado estado--no-ar">No ar</span>' if p["status"] == "No ar" else ""))
    tags = "".join(f"<li>{e(t)}</li>" for t in p["tags"])
    return f'''          <article class="proj revelar">
            {img}
            <div class="proj__corpo">
              <h3>{e(p["nome"])}{st}</h3>
              <p>{e(p["resumo"])}</p>
              <ul class="tags">{tags}</ul>
              <a class="link" href="{pre}projetos/{p["slug"]}.html">Ver detalhes →</a>
            </div>
          </article>'''

def detalhe(p):
    pre = "../"
    c = capa(p); gal = prints(p)
    faixa = FAIXAS.get(p["tier"])
    preco = (f'<p class="preco__v">{faixa[1]}</p><p class="preco__t">Faixa {faixa[0]}, pagamento único. Sem mensalidade do sistema. O valor final depende do que você precisa mudar.</p>' if faixa
             else '<p class="preco__v">Sob consulta</p><p class="preco__t">Conte o que você precisa e eu passo o valor.</p>')
    botoes = []
    if p["demo"]: botoes.append(f'<a class="btn" href="{e(p["demo"])}" target="_blank" rel="noopener noreferrer">Testar ao vivo</a>')
    if p["status"] != "Planejado": botoes.append(f'<a class="btn{" btn--ghost" if p["demo"] else ""}" href="https://github.com/LuisDev171/{e(p["repo"])}" target="_blank" rel="noopener noreferrer">Ver código no GitHub</a>')
    if p["status"] == "Planejado":
        botoes.append(f'<a class="btn" href="{zap("Olá, Luis! Vi o sistema " + p["nome"] + " (agronegócio) no seu portfólio e quero saber mais.")}" target="_blank" rel="noopener noreferrer">Quero saber mais</a>')
    elif p["cat"] != "Python":
        botoes.append(f'<a class="btn btn--ghost" href="{zap("Olá, Luis! Vi o projeto " + p["nome"] + " no seu portfólio e quero algo parecido para o meu negócio.")}" target="_blank" rel="noopener noreferrer">Quero um para o meu negócio</a>')
    estado = f'<span class="estado estado--plan">{e(p["status"])}</span>' if p["status"] == "Planejado" else f'<span class="estado estado--dev">{e(p["status"])}</span>' if p["status"] == "Em desenvolvimento" else (f'<span class="estado estado--no-ar">{e(p["status"])}</span>' if p["status"] == "No ar" else f'<span class="estado">{e(p["status"])}</span>')
    galeria = ""
    if gal:
        figs = "".join(f'<li><img src="{pre}{g}" alt="Tela {i} do app {e(p["nome"])}" width="540" height="1100" loading="lazy"></li>' for i, g in enumerate(gal, 1))
        galeria = f'<section class="secao secao--alt"><div class="container"><h2 class="h2s">Como fica no celular</h2><ul class="galeria">{figs}</ul></div></section>'
    elif c:
        galeria = f'<section class="secao secao--alt"><div class="container"><img class="capa-grande" src="{pre}{c}" alt="Telas do app {e(p["nome"])}" width="1500" height="900"></div></section>'
    codigo = '<p class="texto texto--p">Ainda em planejamento: este sistema ainda não foi desenvolvido. Se ele fizer sentido para a sua propriedade, me chame para combinarmos o que ele precisa ter.</p>' if p["status"] == "Planejado" else f'''<p class="texto texto--p">Código aberto no GitHub, em <a class="link" href="https://github.com/LuisDev171/{e(p["repo"])}" target="_blank" rel="noopener noreferrer">LuisDev171/{e(p["repo"])}</a>.</p>'''
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    outros = [q for q in PROJETOS if q["slug"] != p["slug"] and q["cat"] == p["cat"]][:3]
    if len(outros) < 3: outros += [q for q in PROJETOS if q["slug"] != p["slug"] and q not in outros and q["destaque"]][:3 - len(outros)]
    cards = "\n".join(card(q, pre) for q in outros)
    corpo = f'''    <section class="pagina-hero">
      <div class="container">
        <nav class="migalhas" aria-label="Você está em"><a href="{pre}index.html">Início</a> <span aria-hidden="true">›</span> <a href="{pre}projetos/index.html">Projetos</a> <span aria-hidden="true">›</span> <span aria-current="page">{e(p["nome"])}</span></nav>
        <p class="etiqueta">{e(p["cat"])}</p>
        <h1>{e(p["nome"])} {estado}</h1>
        <p class="hero__lead">{e(p["resumo"])}</p>
        <div class="hero__acoes">{"".join(botoes)}</div>
        <ul class="tags tags--topo">{"".join(f"<li>{e(t)}</li>" for t in p["tags"])}</ul>
      </div>
    </section>
{galeria}
    <section class="secao">
      <div class="container duas">
        <div>
          <h2 class="h2s">O problema</h2>
          <p class="texto">{e(p["problema"])}</p>
          <h2 class="h2s h2s--esp">Como o app resolve</h2>
          <ul class="lista">{li(p["solucao"])}</ul>
        </div>
        <div>
          <h2 class="h2s">O que ele faz</h2>
          <ul class="lista lista--ok">{li(p["recursos"])}</ul>
          <h2 class="h2s h2s--esp">Limites hoje</h2>
          <ul class="lista lista--aviso">{li(p["limites"])}</ul>
        </div>
      </div>
    </section>
    <section class="secao secao--alt">
      <div class="container duas duas--centro">
        <div>
          <h2 class="h2s">Valor</h2>
          <div class="preco">{preco}</div>
          <p class="texto texto--p"><a class="link" href="{pre}servicos.html">Ver todas as faixas de preço →</a></p>
        </div>
        <div>
          <h2 class="h2s">Tecnologias</h2>
          <ul class="tags tags--grande">{"".join(f"<li>{e(t)}</li>" for t in p["tags"])}</ul>
          {codigo}
        </div>
      </div>
    </section>
    <section class="secao">
      <div class="container">
        <h2 class="h2s">Veja também</h2>
        <div class="grade grade--3">
{cards}
        </div>
      </div>
    </section>'''
    return pagina(pre, f'{p["nome"]} | Luis Dev', p["resumo"], corpo, og=capa(p))

def slug_cat(g):
    return {"Para negócios": "negocios", "Agronegócio": "agronegocio", "Finanças": "financas", "Python": "python", "IA e automação": "ia"}.get(g, "outros")

def nota_cat(g):
    if g == "Agronegócio":
        return '<p class="texto texto--p">Linha de sistemas para a propriedade rural, em planejamento: vários usuários, dados na nuvem e uso no campo mesmo com pouco sinal. Nenhum deles está pronto ainda. Se algum faz sentido para você, me chame para conversarmos.</p>'
    return ""

def lista_projetos():
    pre = "../"
    grupos = []
    for g in ["Para negócios", "Agronegócio", "Finanças", "Python", "IA e automação"]:
        itens = [p for p in PROJETOS if p["cat"] == g]
        if itens: grupos.append((g, itens))
    sec = ""
    for i, (g, itens) in enumerate(grupos):
        alt = " secao--alt" if i % 2 else ""
        sec += f'''    <section class="secao{alt}">
      <div class="container">
        <h2 class="h2s" id="{slug_cat(g)}">{e(g)}</h2>
        {nota_cat(g)}
        <div class="grade grade--3">
{chr(10).join(card(p, pre) for p in itens)}
        </div>
      </div>
    </section>
'''
    abas = "".join(f'<a class="aba" href="#{slug_cat(g)}">{e(g)} <span>{len(it)}</span></a>' for g, it in grupos)
    corpo = f'''    <section class="pagina-hero">
      <div class="container">
        <nav class="migalhas" aria-label="Você está em"><a href="{pre}index.html">Início</a> <span aria-hidden="true">›</span> <span aria-current="page">Projetos</span></nav>
        <p class="etiqueta">Portfólio</p>
        <h1>Todos os projetos</h1>
        <nav class="abas-cat" aria-label="Categorias de projetos">{abas}</nav>
        <p class="hero__lead">{len([q for q in PROJETOS if q["status"] != "Planejado"])} projetos prontos ou em andamento, entre apps para pequenos negócios, ferramentas financeiras e estudos em Python. Abra cada um para ver o problema, o que ele faz e o que ainda falta.</p>
      </div>
    </section>
{sec}'''
    return pagina(pre, "Projetos | Luis Dev", "Apps para pequenos negócios feitos por Luis Dev: agenda, fila, orçamentos, cardápio, fidelidade, caixa e mais.", corpo)

def precos():
    pre = ""
    def lst(t): return "".join(f'<li><a href="projetos/{p["slug"]}.html">{e(p["nome"])}</a></li>' for p in PROJETOS if p["tier"] == t)
    outros = "".join(f'<li><a href="projetos/{p["slug"]}.html">{e(p["nome"])}</a></li>' for p in PROJETOS if p["slug"] in ("cartao-na-bio", "fila-facil"))
    corpo = f'''    <section class="pagina-hero">
      <div class="container">
        <nav class="migalhas" aria-label="Você está em"><a href="index.html">Início</a> <span aria-hidden="true">›</span> <span aria-current="page">Preços</span></nav>
        <p class="etiqueta">Serviços e preços</p>
        <h1>Pagamento único. Sem mensalidade do sistema.</h1>
        <p class="hero__lead">Você paga uma vez e o app é seu. Os valores são faixas: o preço final depende do quanto o app precisa ser ajustado ao seu negócio.</p>
        <div class="hero__acoes"><a class="btn" href="{zap("Olá, Luis! Vi a página de preços e quero um orçamento.")}" target="_blank" rel="noopener noreferrer">Pedir orçamento no WhatsApp</a></div>
      </div>
    </section>
    <section class="secao secao--alt">
      <div class="container">
        <div class="grade grade--3">
          <article class="card revelar"><h3>Simples</h3><p class="preco__v">{FAIXAS["simples"][1]}</p><p>Apps de uma função só.</p><ul class="lista lista--sem">{lst("simples")}</ul></article>
          <article class="card revelar"><h3>Gestão</h3><p class="preco__v">{FAIXAS["gestao"][1]}</p><p>Apps com agenda, cobrança, clientes ou estoque.</p><ul class="lista lista--sem">{lst("gestao")}</ul></article>
          <article class="card revelar"><h3>Suporte opcional</h3><p class="preco__v">R$ 29 a R$ 49 por mês</p><p>Ajustes e atendimento no WhatsApp. Só paga quem quiser.</p></article>
        </div>
        <p class="texto texto--p">Combo: no segundo app, quando levar dois juntos, o desconto é de 15%. <b>Cartão na Bio</b> e <b>Fila Fácil</b> têm o valor combinado no orçamento:</p>
        <ul class="lista lista--sem lista--linha">{outros}</ul>
      </div>
    </section>
    <section class="secao">
      <div class="container duas">
        <div>
          <h2 class="h2s">O que está incluso</h2>
          <ul class="lista lista--ok">
            <li>App configurado com o nome, as cores e os serviços do seu negócio</li>
            <li>Publicado em um link e instalável no celular</li>
            <li>Treinamento de 30 minutos para usar</li>
            <li>Código seu: sem taxa mensal do sistema</li>
          </ul>
        </div>
        <div>
          <h2 class="h2s">Perguntas frequentes</h2>
          <details class="faq"><summary>Onde ficam os meus dados?</summary><p>Nos apps simples, no próprio aparelho. Por isso há botão de cópia de segurança. Se você quiser os dados na nuvem e em vários aparelhos, isso entra como etapa extra no orçamento.</p></details>
          <details class="faq"><summary>Precisa de internet?</summary><p>Depois da primeira visita, os apps abrem sem internet. Enviar mensagem pelo WhatsApp precisa de conexão.</p></details>
          <details class="faq"><summary>Posso pedir mudanças?</summary><p>Pode. A faixa de preço já considera ajustes de itens, cores e textos. Funções novas são combinadas antes.</p></details>
          <details class="faq"><summary>Como funciona o pagamento?</summary><p>Combinamos no WhatsApp. Você vê o app funcionando antes de fechar.</p></details>
        </div>
      </div>
    </section>'''
    return pagina(pre, "Serviços e preços | Luis Dev", "Faixas de preço dos apps para pequenos negócios: pagamento único, sem mensalidade do sistema.", corpo)

def secao_home():
    destaques = [p for p in PROJETOS if p["destaque"]]
    return f'''    <!-- ============ PROJETOS ============ -->
    <section class="secao secao--alt" id="projetos">
      <div class="container">
        <header class="secao__cab revelar">
          <p class="etiqueta">Portfólio</p>
          <h2>Projetos que eu já construí</h2>
          <p class="secao__sub">Cada um funciona no celular e pode ser instalado como aplicativo. Abra o projeto para ver o problema que ele resolve e o que ainda falta.</p>
        </header>

        <div class="grade grade--3">
{chr(10).join(card(p, "") for p in destaques)}
        </div>
        <p class="mais"><a class="btn btn--ghost" href="projetos/index.html">Ver os {len([q for q in PROJETOS if q["status"] != "Planejado"])} projetos</a> <a class="btn btn--ghost" href="servicos.html">Ver preços</a></p>
      </div>
    </section>

'''
def grava(rel, txt):
    d = os.path.join(RAIZ, rel); os.makedirs(os.path.dirname(d), exist_ok=True)
    open(d, "w", encoding="utf-8").write(txt)

if __name__ == "__main__":
    for p in PROJETOS: grava(f"projetos/{p['slug']}.html", detalhe(p))
    grava("projetos/index.html", lista_projetos())
    grava("servicos.html", precos())
    ix = open(os.path.join(RAIZ, "index.html"), encoding="utf-8").read()
    novo = re.sub(r"    <!-- ============ PROJETOS ============ -->.*?(?=    <!-- ============ PROCESSO ============ -->)", lambda m: secao_home(), ix, flags=re.S)
    grava("index.html", novo)
    print("geradas", len(PROJETOS), "páginas de projeto + lista + preços")
