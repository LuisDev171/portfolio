"""Monta as imagens dos projetos novos: capa 1500x900 e prints individuais.
Uso: python tools/imagens.py   (precisa de Pillow e dos prints originais em PRINTS)"""
import os, sys
from PIL import Image, ImageDraw
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = sys.argv[1] if len(sys.argv) > 1 else "."
FONTES = {
  "mensalidade-facil": [("mens_test/m_1painel.png",0),("mens_test/m_3pix.png",0),("mens_test/m_6alunos.png",0)],
  "agenda-barber":     [("banner_agenda/m_agenda.png",0),("banner_agenda/m_c3.png",0),("banner_agenda/m_c5.png",0)],
  "orca-facil":        [("orca_test/m_1painel.png",0),("orca_test/m_4lista.png",0),("orca_test/m_7doc.png",0)],
  "volta-cliente":     [("volta_test/m_1painel.png",0),("volta_test/m_3visita.png",0),("volta_test/m_6detalhe.png",0)],
  "cartao-na-bio":     [("cartao_test/m_1editor.png",1),("cartao_test/m_3cartao.png",1),("cartao_test/m_2publicar.png",1)],
  "ficha-facil":       [("shots_new/f1lista.png",0),("shots_new/f3assina.png",0),("shots_new/f2doc.png",0)],
  "os-facil":          [("shots_new/o1lista.png",0),("shots_new/o2os.png",0),("shots_new/o3valores.png",0)],
  "pet-facil":         [("shots_new/p1avisar.png",0),("shots_new/p2pets.png",0),("shots_new/p3pet.png",0)],
  "marmita-facil":     [("shots_new/m1hoje.png",0),("shots_new/m2novo.png",0),("shots_new/m3pedido.png",0)],
  "lava-jato-facil":   [("shots_new/l1hoje.png",0),("shots_new/l2nova.png",0),("shots_new/l3retorno.png",0)],
  "rifa-facil":        [("shots_new/r1lista.png",0),("shots_new/r2grade.png",0),("shots_new/r3comp.png",0)],
  "treino-facil":      [("shots_new/t1alunos.png",0),("shots_new/t2aluno.png",0),("shots_new/t4treino.png",0)],
  "locacao-facil":     [("shots_loc/l1agenda.png",0),("shots_loc/l3nova.png",0),("shots_loc/l2locacao.png",0)],
  "aula-facil":        [("shots_aula/a1hoje.png",0),("shots_aula/a2aluno.png",0),("shots_aula/a3nova.png",0)],
  "obra-facil":        [("shots_obra/o1obras.png",0),("shots_obra/o2obra.png",0),("shots_obra/o3lanca.png",0)],
  "salao-facil":       [("shots_salao/s1agenda.png",0),("shots_salao/s4novo.png",0),("shots_salao/s3clientes.png",0)],
  "aluguel-facil":     [("alug/prints/1mes.jpg",0),("alug/prints/2imovel.jpg",0),("alug/prints/3imoveis.jpg",0)],
  "fiado-facil":       [("fiado/prints/1fiado.jpg",0),("fiado/prints/2cliente.jpg",0),("fiado/prints/3clientes.jpg",0)],
  "comanda-facil":     [("comanda/prints/1mesas.jpg",0),("comanda/prints/2comanda.jpg",0),("comanda/prints/3caixa.jpg",0)],
  "consulta-facil":    [("consulta/prints/1agenda.jpg",0),("consulta/prints/2consulta.jpg",0),("consulta/prints/3pacientes.jpg",0)],
  "frete-facil":       [("frete/prints/1hoje.jpg",0),("frete/prints/3acerto.jpg",0),("frete/prints/4mes.jpg",0)],
  "diarista-facil":    [("diarista/prints/1semana.jpg",0),("diarista/prints/3clientes.jpg",0),("diarista/prints/4ganhos.jpg",0)],
  "condominio-facil":  [("condo/prints/1taxas.jpg",0),("condo/prints/2unidade.jpg",0),("condo/prints/4caixa.jpg",0)],
  "comissao-facil":    [("comis/prints/1vendas.jpg",0),("comis/prints/2receber.jpg",0),("comis/prints/4mes.jpg",0)],
  "igreja-facil":      [("igreja/prints/1inicio.jpg",0),("igreja/prints/3membro.jpg",0),("igreja/prints/4caixa.jpg",0)],
  "mecanico-facil":    [("mecanico/prints/1oficina.jpg",0),("mecanico/prints/2ordem.jpg",0),("mecanico/prints/4mes.jpg",0)],
  "encomenda-facil":   [("encomenda/prints/1agenda.jpg",0),("encomenda/prints/3receber.jpg",0),("encomenda/prints/4mes.jpg",0)],
  "agro-operacoes-campo": [("campo/prints/1-talhoes.jpg",0),("campo/prints/5-custos.jpg",0),("campo/prints/4-atividades.jpg",0)],
  "agro-almoxarifado": [("almox/prints/1-estoque.jpg",0),("almox/prints/4-alertas.jpg",0),("almox/prints/2-item.jpg",0)],
  "agro-rebanho": [("rebanho/prints/1-rebanho.jpg",0),("rebanho/prints/2-animal.jpg",0),("rebanho/prints/4-alertas.jpg",0)],
  "agro-controladoria": [("controladoria/prints/1-contas.jpg",0),("controladoria/prints/4-resultado.jpg",0),("controladoria/prints/5-caixa.jpg",0)],
  "agro-frota": [("frota/prints/1-frota.jpg",0),("frota/prints/2-maquina.jpg",0),("frota/prints/4-alertas.jpg",0)],
  "agro-safra": [("safra/prints/1-safra.jpg",0),("safra/prints/2-talhao.jpg",0),("safra/prints/4-alertas.jpg",0)],
  "agro-leite": [("leite/prints/1-hoje.jpg",0),("leite/prints/2-vaca.jpg",0),("leite/prints/5-mes.jpg",0)],
  "agro-mao-de-obra": [("mao/prints/1-hoje.jpg",0),("mao/prints/2-pessoa.jpg",0),("mao/prints/5-mes.jpg",0)],
  "agro-graos": [("graos/prints/1-estoque.jpg",0),("graos/prints/2-local.jpg",0),("graos/prints/5-vendas.jpg",0)],
  "agro-painel": [("painel/prints/1-resumo.jpg",0),("painel/prints/2-atencao.jpg",0),("painel/prints/3-areas.jpg",0)],
  "fila-facil":        [("fila_test/m_6demo.png",1),("fila_test/m_3hoje.png",1),("fila_test/m_4cartaz.png",0)],
}
def arredonda(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.size[0]-1,im.size[1]-1), r, fill=255)
    im = im.convert("RGBA"); im.putalpha(m); return im
def carrega(path):
    im = Image.open(os.path.join(S, path)).convert("RGB")
    w, h = im.size
    return im.crop((0, 0, w, min(h, int(w * 2.05))))     # topo da tela, formato de celular
SO=os.environ.get('SO','').split(',') if os.environ.get('SO') else None
for slug, fontes in FONTES.items():
    if SO and slug not in SO: continue
    pasta = os.path.join(RAIZ, "img", "projetos", slug); os.makedirs(pasta, exist_ok=True)
    shots = [carrega(p) for p, _ in fontes]
    for i, im in enumerate(shots, 1):
        im.resize((540, int(540 * im.size[1] / im.size[0]))).save(os.path.join(pasta, f"{i}.jpg"), quality=84)
    capa = Image.new("RGB", (1500, 900), (17, 11, 29))
    g = ImageDraw.Draw(capa)
    for y in range(900):                                   # fundo com leve degradê roxo
        t = y / 900; g.line((0, y, 1500, y), fill=(int(26-12*t), int(18-8*t), int(48-20*t)))
    ph = 700; x = 1500 // 2 - (3 * 330 + 2 * 40) // 2
    for i, im in enumerate(shots):
        w = int(ph * im.size[0] / im.size[1]); t = im.resize((w, ph))
        t = arredonda(t, 34)
        mold = Image.new("RGBA", (w + 12, ph + 12), (0, 0, 0, 0)); ImageDraw.Draw(mold).rounded_rectangle((0, 0, w + 11, ph + 11), 40, fill=(139, 77, 255, 255))
        yy = 100 + (30 if i == 1 else (0 if i == 0 else 60))
        capa.paste(mold, (x - 6, yy - 6), mold); capa.paste(t, (x, yy), t); x += w + 40
    capa.save(os.path.join(pasta, "capa.jpg"), quality=86)
    print("ok", slug)
