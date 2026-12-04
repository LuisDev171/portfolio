# Site de Portfólio · Luis Dev

Site pessoal para apresentar serviços e projetos, com botão de orçamento pelo WhatsApp.
Feito com **HTML, CSS e JavaScript puros**, sem build e sem bibliotecas.

## Como abrir no VS Code

1. Abra o VS Code, clique em **File → Open Folder** e escolha esta pasta (`portfolio`).
2. Quando o VS Code perguntar sobre as extensões recomendadas, clique em **Install**.
3. Abra o `index.html`, clique com o botão direito e escolha **Open with Live Server**
   (ou clique em **Go Live**, no canto inferior direito).
4. O site abre no navegador e atualiza sozinho quando você salva um arquivo.

## Estrutura

```
portfolio/
├── index.html          → a home (textos, seções, links)
├── servicos.html       → faixas de preço e perguntas frequentes (gerada)
├── projetos/           → uma página para cada projeto + a lista de todos (geradas)
├── css/style.css       → o visual (cores, tamanhos, responsivo)
├── js/main.js          → o comportamento (menu, formulário, WhatsApp)
├── img/                → logo, favicon, capas e prints dos projetos
└── tools/
    ├── projetos.py     → os dados de cada projeto (textos, preço, links)
    ├── gerar.py        → monta as páginas a partir dos dados
    └── imagens.py      → monta as capas e os prints dos apps novos
```

## O que editar

| Quero mudar | Onde |
|---|---|
| Cores do site | `css/style.css`, bloco `:root` no começo |
| Número do WhatsApp | `js/main.js` (`WHATSAPP`) e os links `wa.me` do `index.html` |
| Texto, preço ou link de um projeto | `tools/projetos.py`, depois rode `python tools/gerar.py` |
| Adicionar um projeto | copie um bloco em `tools/projetos.py`, ponha as imagens em `img/projetos/<nome>/` e rode `python tools/gerar.py` |
| Botão "Testar ao vivo" de um projeto | ative o GitHub Pages dele, preencha `demo=` em `tools/projetos.py` e rode `python tools/gerar.py` |
| Textos da home e serviços | `index.html` (a seção de projetos é refeita pelo `gerar.py`) |

## Páginas geradas

As páginas em `projetos/` e `servicos.html` são geradas por `tools/gerar.py` (Python 3, sem instalar nada). **Não edite essas páginas à mão**: a próxima geração apaga a mudança. Edite `tools/projetos.py` e rode de novo.

## Publicar grátis

- **GitHub Pages:** suba a pasta para um repositório, depois **Settings → Pages**, branch `main`, pasta `/ (root)`.
- **Netlify ou Cloudflare Pages:** arraste a pasta no painel deles.

---
Feito por **Luis Dev** · (12) 99249-8702 · [@luisrlq171](https://instagram.com/luisrlq171)
