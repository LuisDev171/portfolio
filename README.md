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
├── index.html      → o conteúdo (textos, seções, links)
├── css/style.css   → o visual (cores, tamanhos, responsivo)
├── js/main.js      → o comportamento (menu, formulário, WhatsApp)
└── img/            → logo, favicon e prints dos projetos
```

## O que editar

| Quero mudar | Onde |
|---|---|
| Cores do site | `css/style.css`, bloco `:root` no começo |
| Número do WhatsApp | `js/main.js` (`WHATSAPP`) e os links `wa.me` do `index.html` |
| Adicionar um projeto | `index.html`, copie um bloco `<article class="proj">` |
| Textos e serviços | `index.html` |

## Publicar grátis

- **GitHub Pages:** suba a pasta para um repositório, depois **Settings → Pages**, branch `main`, pasta `/ (root)`.
- **Netlify ou Cloudflare Pages:** arraste a pasta no painel deles.

---
Feito por **Luis Dev** · (12) 99249-8702 · [@luisrlq171](https://instagram.com/luisrlq171)
