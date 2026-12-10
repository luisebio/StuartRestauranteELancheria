#!/usr/bin/env python3
"""Cardápio do Stuart (fonte: loja no Anota AI). Gera o HTML e injeta em index.html."""
import html, pathlib

# (id, nome da aba, [(item, descrição, preço, preço_antigo)])
MENU = [
 ("almoco", "Prato do dia", [
  ("Marmitex Econômico", "1 carne e 4 acompanhamentos", 16, None),
  ("Marmitex 1 Carne", "", 20, None),
  ("Marmitex 2 Carnes", "", 24, None)]),
 ("refeicoes", "Refeições", [
  ("À la minuta Frango", "Arroz, feijão, fritas, filé de frango, ovo e salada", 24, None),
  ("À la minuta Calabresa", "Arroz, feijão, fritas, calabresa, ovo e salada", 26, None),
  ("À la minuta Carne", "Arroz, feijão, fritas, bife bovino, ovo e salada", 28, None),
  ("À la minuta Coração", "Arroz, feijão, fritas, coração de frango, ovo e salada", 30, None),
  ("À la minuta Chuleta", "Arroz, feijão, fritas, chuleta bovina, ovo e salada", 32, None),
  ("Strogonoff de Carne", "Arroz, strogonoff e batata palha", 24, None),
  ("Massa Bolonhesa", "Massa, molho bolonhesa, queijo e tempero verde", 24, None),
  ("Massa Strogonoff", "Massa com molho de strogonoff de carne", 24, None),
  ("Massa Parmegiana Frango", "Massa, filé de frango, presunto, queijo e molho", 26, None),
  ("Massa Parmegiana Carne", "Massa, bife bovino, presunto, queijo e molho", 28, None),
  ("Parmegiana Frango", "Arroz, feijão, fritas, filé de frango, presunto, queijo, molho e salada", 32, None),
  ("Parmegiana Carne", "Arroz, feijão, fritas, bife bovino, presunto, queijo, molho e salada", 34, None)]),
 ("xis", "Xis", [
  ("Xis Vegetariano", "Anéis de cebola, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 19.99, 20),
  ("Xis Frango", "Iscas de frango, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 19.99, 22),
  ("Xis Carne", "Hambúrguer de carne, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 19.99, 24),
  ("Xis Calabresa", "Calabresa grelhada, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 19.99, 26),
  ("Xis Bacon", "Bacon em cubos, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 28, None),
  ("Xis Strogonoff", "Strogonoff de carne, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 30, None),
  ("Xis Coração", "Coração de frango, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 32, None),
  ("Xis Filé", "Iscas de filé, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 34, None),
  ("Xis Duplo", "2 hambúrgueres de carne, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 36, None),
  ("Xis Tudo", "Iscas de carne, frango, calabresa, bacon e coração, ovo, queijo, tomate, alface, milho, ervilha, catchup, mostarda e maionese", 38, None)]),
 ("dogs", "Dogs", [
  ("Dog Aberto Simples 20cm", "Tomate, cebola, milho, ervilha, batata palha, molho de tomate, catchup, mostarda e queijo ralado", 16, None),
  ("Dog Aberto Duplo 30cm", "Tomate, cebola, milho, ervilha, batata palha, molho de tomate, catchup, mostarda, maionese e queijo ralado", 22, None),
  ("Dog Simples Prensado 20cm", "Tomate, cebola, milho, ervilha, batata palha, molho de tomate, catchup, mostarda e maionese", 17, None),
  ("Dog Duplo Prensado 30cm", "Tomate, cebola, milho, ervilha, batata palha, molho de tomate, catchup, mostarda e maionese", 24, None),
  ("Dog Linguiça 20cm", "Tomate, cebola, milho, ervilha, batata palha, molho de tomate, catchup, mostarda e maionese", 18, None),
  ("Dog Duplo Linguiça 30cm", "Tomate, cebola, milho, ervilha, batata palha, molho de tomate, catchup, mostarda e maionese", 26, None),
  ("Dog Entreveiro 20cm", "Tomate, cebola, batata palha, queijo e mix de carnes (alcatra, bacon, coração, calabresa e frango)", 27, None),
  ("Dog Entreveiro 30cm", "Tomate, cebola, batata palha, queijo e mix de carnes (alcatra, bacon, coração, calabresa e frango)", 35, None)]),
 ("burger", "Hambúrguer", [
  ("Burguer Carne", "Tomate, alface, cebola, queijo e maionese artesanal", 20, None),
  ("Burguer Carne e Calabresa", "Tomate, alface, cebola, queijo e maionese artesanal", 24, None),
  ("Burguer Carne e Bacon", "Tomate, alface, cebola, queijo e maionese artesanal", 26, None),
  ("Burguer Duplo Carne", "Tomate, alface, cebola, queijo e maionese artesanal", 28, None)]),
 ("salgados", "Salgados e pastéis", [
  ("Enroladinho de Salsicha", "", 8, None),
  ("Torrada Simples", "Pão, maionese, presunto e queijo", 12, None),
  ("Torrada com Ovo", "Pão, maionese, 2 ovos, presunto e queijo", 16, None),
  ("Pastel Frango e Ovo", "", 12, None), ("Pastel Carne e Ovo", "", 12, None),
  ("Pastel Frango com Catupiry", "", 14, None), ("Pastel Carne e Queijo", "", 14, None),
  ("Pastel Calabresa e Queijo", "", 14, None), ("Pastel de Queijo", "", 14, None),
  ("Pastel Chocolate Preto", "", 15, None), ("Pastel Chocolate Branco", "", 15, None),
  ("Pastel Stikadinho", "", 15, None), ("Pastel Napolitano", "", 15, None),
  ("Pastel Negresco", "", 15, None), ("Pastel Chocolate Branco com Cookies", "", 15, None)]),
 ("petiscos", "Petiscos", [
  ("Anéis de Cebola 250g", "", 20, None),
  ("Fritas Média 400g", "", 20, None),
  ("Fritas Grande 675g", "", 28, None),
  ("Calabresa com Fritas", "450g de fritas, 350g de calabresa, maionese caseira e farofa temperada", 40, None),
  ("Coração com Fritas", "450g de fritas, 350g de coração, maionese caseira e farofa temperada", 45, None),
  ("Picado Mini", "Polenta frita, anéis de cebola, fritas, calabresa, coração e frango. Serve 1 a 2 pessoas", 49, None),
  ("Picado Colonial Médio", "Iscas de alcatra, coração, frango e calabresa, fritas, queijo, pepino, azeitona, cebolinha e ovo de codorna, com maionese caseira e farofa. Serve 2 a 3 pessoas", 69, None),
  ("Picado Premium", "Picanha, calabresa, polenta ou fritas e anéis de cebola, com maionese caseira e farofa. Serve 2 a 3 pessoas", 79, None),
  ("Picadão Colonial Grande", "Iscas de alcatra, coração, frango e calabresa, fritas, queijo, pepino, azeitona, cebolinha e ovo de codorna, com maionese caseira e farofa. Serve 3 a 4 pessoas", 89, None),
  ("Picadão Master", "Picanha, iscas de alcatra, coração, frango e calabresa, fritas, polenta, queijo, pepino, azeitona, cebolinha e ovo de codorna, com maionese caseira e farofa. Serve 3 a 4 pessoas", 99, None),
  ("Picadão Gold", "Picanha, calabresa, iscas de frango, anéis de cebola, fritas e polenta, com maionese caseira e farofa. Serve 4 a 5 pessoas", 109, None)]),
 ("combos", "Combos", [
  ("Combo 1 Kids", "Hambúrguer com carne, queijo e maionese, fritas e refri 200ml", 22, 26),
  ("Combo 2 Burguer Carne", "Hambúrguer, fritas e refri lata", 30, 34),
  ("Combo 3 Burguer Duplo", "Hambúrguer duplo, fritas e refri 600ml", 40, 44),
  ("Combo 4 Xis Carne", "Xis, fritas e refri lata", 35, 38),
  ("Combo 5 Xis Tudo", "Xis Tudo, fritas e refri 600ml", 49, 54),
  ("Combo 6 Dog Simples", "Dog, fritas e refri lata", 29, 32),
  ("Combo 7 Dog Duplo", "Dog duplo, fritas e refri 600ml", 39, 42),
  ("Combo 8 Casal", "2 hambúrgueres, fritas, calabresa e refri 600ml", 75, 89),
  ("Combo 9 Família", "4 hambúrgueres, fritas e refri 2 litros", 99, 109),
  ("Combo 10 Super Família", "5 xis carne ou frango e refri 2 litros", 115, 129)]),
 ("bebidas", "Bebidas", [
  ("Refrigerante lata", "", None, None), ("Refrigerante 600ml", "", None, None),
  ("Refrigerante 1 litro", "", None, None), ("Refrigerante 2 litros", "", None, None),
  ("Sucos 500ml", "", None, None), ("Cerveja latão", "", None, None), ("Long neck", "", None, None),
  ("Água mineral 500ml", "", 4, None), ("Água mineral com gás 500ml", "", 4, None)]),
 ("extras", "Porções individuais e sobremesas", [
  ("Arroz 200g", "", 5, None), ("Feijão 200g", "", 5, None), ("Massa 100g", "", 5, None),
  ("Salada", "", 5, None), ("Ovo frito (unidade)", "", 2.5, None), ("Fritas 150g", "", 8, None),
  ("Anéis de cebola 100g", "", 8, None), ("Bife de carne (unidade)", "", 12, None),
  ("Filé de frango (unidade)", "", 9, None),
  ("Mousse 140g", "", 5, None), ("Pudim 140g", "", 5, None), ("Tortinha 140g", "", 5, None),
  ("Gelatina mix 140g", "", 5, None), ("Sagu de vinho 140g", "", 5, None), ("Tortinha grande 200g", "", 8, None)]),
 ("bomboniere", "Bomboniere", [
  ("Bombom Ouro Branco", "", 2.5, None), ("Bombom Amor Carioca", "", 2.5, None),
  ("Chokito 32g", "", 6, None), ("Prestígio 38g", "", 6, None), ("Snickers branco 42g", "", 6, None),
  ("Kit Kat 41,5g", "", 6, None), ("Kit Kat branco 41,5g", "", 6, None),
  ("Stikadinho 70g", "", 9.99, None), ("Napolitano 70g", "", 9.99, None),
  ("Trident (morango, tutti-frutti, menta ou canela)", "", 5, None),
  ("Halls (preto, azul, verde ou morango)", "", 3, None)]),
]

def brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

out = ['<nav class="cats" aria-label="Categorias do cardápio">']
for k, label, _ in MENU:
    out.append(f'<a href="#c-{k}">{html.escape(label)}</a>')
out.append('</nav>\n    </div>')
for k, label, items in MENU:
    out.append(f'<section class="cat" id="c-{k}"><h3>{html.escape(label)} <span>{len(items)}</span></h3><ul>')
    for name, desc, price, old in items:
        d = f'<small>{html.escape(desc)}</small>' if desc else ''
        if price is None:
            p = '<b class="ask">consulte</b>'
        elif old:
            p = f'<b class="promo"><s>{brl(old)}</s>{brl(price)}</b>'
        else:
            p = f'<b>{brl(price)}</b>'
        key = html.escape((name + " " + desc + " " + label).lower(), quote=True)
        out.append(f'<li data-q="{key}"><span class="nm"><strong>{html.escape(name)}</strong>{d}</span>{p}</li>')
    out.append('</ul></section>')

here = pathlib.Path(__file__).parent
src = (here / "index.template.html").read_text()
(here / "index.html").write_text(src.replace("<!--MENU-->", "\n".join(out)))
print("ok", sum(len(c[2]) for c in MENU), "itens")
