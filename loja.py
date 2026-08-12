
cosmetico = {'name':'cosmetico','batom': 3, 'protetor solar':40, 'rimel':15, 'hidratante':25, 'esmalte':4.5}
medicamento = {'name':'medicamento','vitamina c':10, 'dipirona':5, 'antigripal':20, 'antiacido':7, 'antigases':15}
bomboniere = {'name':'bomboniere','bala':0.10, 'chocolate':5, 'chiclete': 2}
carrinho = {}
for seção in cosmetico, medicamento, bomboniere :
    compras = input(f'você esta na seção de {seção["name"]}! o que deseja comprar: {seção}').lower()
    carrinho.update({compras:seção.pop(compras)})
print(f'voce comprou {list(carrinho.keys())} seu total ficou ',sum(carrinho.values()),'!')
pagamento = input('insira a forma de pagamento(dinheiro ou cartão):').lower()
if "dinheiro" in pagamento: 
    carteira = float(input('insira o valor que ira pagar:'))
    print(f'seu troco é',carteira - sum(carrinho.values()),'! Agradeçemos a preferencia, volte sempre!')
elif "cartão" in pagamento:
    print(f'insira os dados do cartão!')
