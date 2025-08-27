import os
from reportlab.lib.pagesizes import A2, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.lib.utils import ImageReader

# Dados do cardápio
cardapio_comidas = {
    "Jantinhas": [
        ("Churrasquinho", "R$38,00"),
        ("Jantinha M", "R$23,00"), 
        ("Jantinha G", "R$25,00")
    ],
    "Espetinhos": [
        ("Bife de Picanha", "R$23,00"), ("Contrafilé", "R$10,00"),
        ("Cupim", "R$10,00"), 
        ("Frango com Bacon", "R$10,00"),
        ("Coração", "R$10,00"), 
        ("Linguiça de Porco", "R$10,00"),
        ("Queijo Provolone", "R$10,00"),
        ("Queijo Coalho", "R$10,00")
    ],
    "Porções": [
        ("Croquete ou Quibe", "R$30,00"), 
        ("Batata Especial G", "R$40,00"), 
        ("Batata Especial P", "R$30,00"), 
        ("Batata Simples G", "R$30,00"), 
        ("Batata Simples P", "R$20,00")
    ],
    "Peixes": [
        ("Tilápia G", "R$55,00"), 
        ("Tilápia P", "R$30,00")
    ]
}

cardapio_bebidas = {
    "Cerveja 600ml": [
        ("Heineken 600ml", "R$15,00"),
        ("Original 600ml", "R$13,00"), 
        ("Antarctica 600ml", "R$10,00"),
        ("Amstel 600ml", "R$10,00"),
        ("Skol 600ml", "R$10,00")
    ],
    "Cervejas Lata": [
        ("Antarctica Original Lata", "R$5,00"),
        ("Amstral Lata", "R$5,00"),
        ("Antarctica Lata", "R$5,00"),
        ("Skol Lata", "R$5,00")
    ],
    "Long Neck": [
        ("Heineken Long Neck", "R$10,00"),
        ("Ice Limão", "R$8,00")
    ],
    "Cervejas 300": [
        ("Antarctica Barriguinha", "R$4,00"),
        ("Skol Barriguinha", "R$4,00")
    ],
    "Sucos": [
        ("Abacaxi", "R$10,00"),
        ("Abacaxi com Hortelã", "R$10,00"),
        ("Acerola", "R$10,00"),
        ("Caju", "R$10,00"),
        ("Cupuaçu", "R$10,00"),
        ("Maracujá", "R$10,00"),
        ("Morango", "R$10,00"),
        ("Uva", "R$10,00")
    ],
    "Cremes": [
        ("Abacaxi", "R$13,00"),
        ("Abacaxi com Hortelã", "R$13,00"),
        ("Acerola", "R$13,00"),
        ("Cupuaçu", "R$13,00"),
        ("Maracujá", "R$13,00"),
        ("Morango", "R$13,00"),
        ("Uva", "R$13,00")
    ]
}

# Criando PDF
custom_page = (70*cm, 30*cm)
c = canvas.Canvas("Cardapio_Texas_Grill.pdf", pagesize=custom_page)
largura, altura = custom_page

# Cores
text_color = HexColor("#f3ead7")
accent_color = HexColor("#b38b59")

# Função para verificar se a imagem existe
def imagem_existe(caminho):
    return os.path.exists(caminho)

# Função para desenhar cardápio
def desenhar_cardapio(titulo, dados, usar_imagem=None, max_cols=4):
    # Verificar se a imagem existe
    if usar_imagem and imagem_existe(usar_imagem):
        fundo = ImageReader(usar_imagem)
        c.drawImage(fundo, 0, 0, largura, altura)
    else:
        # Fundo preto padrão se a imagem não existir
        c.setFillColor(HexColor("#000000"))
        c.rect(0, 0, largura, altura, stroke=0, fill=1)

    # Resto do código mantido igual...
    # === Cabeçalho ===
    c.setFillColor(text_color)
    c.setFont("Helvetica-Bold", 65)
    c.drawCentredString(largura/2, altura - 4*cm, titulo)

    # === Configurações ===
    row_height = 1.4*cm
    col_width = 14*cm
    total_width = max_cols * col_width
    start_x = (largura - total_width) / 2
    y = altura - 7*cm

    categorias = list(dados.items())

    for i in range(0, len(categorias), max_cols):
        bloco = categorias[i:i+max_cols]
        menor_y = y

        for j, (categoria, itens) in enumerate(bloco):
            col_x = start_x + j * col_width
            y_col = y

            c.setFont("Helvetica-Bold", 32)
            c.setFillColor(accent_color)
            c.drawString(col_x, y_col, categoria)
            y_col -= row_height

            c.setFont("Helvetica", 24)
            c.setFillColor(text_color)
            for nome, preco in itens:
                c.drawString(col_x, y_col, f"{nome} - {preco}")
                y_col -= row_height

            if y_col < menor_y:
                menor_y = y_col

        y = menor_y - (1.5 * row_height)

# Página 1 - Comidas
desenhar_cardapio("Texas Grill - Comidas", cardapio_comidas, usar_imagem="Imagens/fundo_texas_grill.png")
c.showPage()

# Página 2 - Bebidas
desenhar_cardapio("Texas Grill - Bebidas & Sucos", cardapio_bebidas, usar_imagem="Imagens/fundo_texas_grill.png")
c.showPage()

c.save()
print("PDF do cardápio gerado com sucesso!")
