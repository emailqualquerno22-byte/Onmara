#!/usr/bin/env python3
# Script para gerar imagem usando PIL/Pillow
# Cria uma representação visual de IA em ação no Brasil

try:
    from PIL import Image, ImageDraw, ImageFont
    import math
    
    # Criar imagem 1920x1080
    width, height = 1920, 1080
    img = Image.new('RGB', (width, height), color='#1a1a2e')
    draw = ImageDraw.Draw(img)
    
    # Fundo com gradiente azul escuro
    for y in range(height):
        color_value = int(26 + (y/height) * 30)
        draw.line([(0, y), (width, y)], fill=(color_value, color_value, 45))
    
    # Desenhar elementos principais
    
    # 1. Ícone de IA central (cérebro digital)
    cx, cy = width // 2, height // 2
    brain_radius = 80
    # Circuitos do cérebro
    for angle in range(0, 360, 30):
        x1 = cx + brain_radius * math.cos(math.radians(angle))
        y1 = cy + brain_radius * math.sin(math.radians(angle))
        x2 = cx + (brain_radius + 20) * math.cos(math.radians(angle))
        y2 = cy + (brain_radius + 20) * math.sin(math.radians(angle))
        draw.line([(x1, y1), (x2, y2)], fill=(0, 255, 255), width=2)
    
    # Nó central
    draw.ellipse([cx-15, cy-15, cx+15, cy+15], fill=(0, 255, 255))
    
    # 2. Conexões para diferentes aplicações
    connections = [
        (cx, cy, cx - 300, cy - 200, "Fintech\n(Pix, Crédito)"),
        (cx, cy, cx + 300, cy - 200, "Saúde\n(Triagem, Diagnóstico)"),
        (cx, cy, cx - 350, cy + 100, "Agricultura\n(Satélite, Colheita)"),
        (cx, cy, cx + 350, cy + 100, "Logística\n(Entrega, Trânsito)"),
    ]
    
    colors = [(255, 100, 100), (100, 255, 100), (100, 100, 255), (255, 255, 100)]
    
    for i, (x1, y1, x2, y2, label) in enumerate(connections):
        # Linha de conexão com animação pulsante
        for pulse in range(0, 20, 2):
            offset = pulse * 2
            draw.line([(x1 + offset, y1), (x2 - offset, y2)], fill=colors[i], width=3)
        
        # Nó de conexão
        draw.ellipse([x2-15, y2-15, x2+15, y2+15], fill=colors[i])
        
        # Rótulo
        label_x = x2 + 20 if x2 > cx else x2 - 120
        draw.text((label_x, y2 - 20), label, fill=(255, 255, 255))
    
    # 3. Elementos decorativos do Brasil
    # Estrelas do mapa do Brasil
    for y in range(50, 200, 30):
        for x in range(100, 300, 30):
            if (x + y) % 2 == 0:
                draw.ellipse([x-2, y-2, x+2, y+2], fill=(255, 255, 0))
    
    # 4. Textos informativos
    draw.text((50, 50), "IA Autônoma no Brasil - 2026", fill=(255, 255, 255))
    draw.text((50, 100), "Modelos: DeepSeek V4, MiniMax M3, GROK-3", fill=(200, 200, 255))
    
    # 5. Estatísticas
    stats = [
        "Pix: 300M+ transações/dia",
        "IA Médica: 92% precisão",
        "Agricultura: 94% eficiência",
        "Chatbots: 85% atendimento autônomo"
    ]
    
    for i, stat in enumerate(stats):
        y_pos = height - 150 + i * 30
        draw.rectangle([50, y_pos, width-50, y_pos+25], outline=(0, 255, 255))
        draw.text((60, y_pos + 5), stat, fill=(0, 255, 255))
    
    # Salvar imagem
    img.save('/workspace/77b66668-1133-47bc-8cf5-7fbc3d435b3b/sessions/agent_c06a0b8e-0fd3-4e48-b34a-700e7af23815/ia_brasil_2026.png')
    print("Imagem gerada com sucesso: ia_brasil_2026.png")
    
except ImportError:
    # Fallback - criar arquivo de texto com descrição da imagem
    print("PIL não disponível - criando descrição da imagem")
    description = """
=== DESCRIÇÃO DA IMAGEM: IA AUTÔNOMA NO BRASIL 2026 ===

CENA: Uma visão conceitual da inteligência artificial autônoma no Brasil em 2026

ELEMENTOS VISUAIS:
1. CÉREBRO DIGITAL CENTRAL - Representando a IA principal
   - Conexões em circuito com pulsos azuis brancos
   - Nó central brilhante ciano

2. QUATRO APLICAÇÕES PRINCIPAIS:
   - FINTECH (vermelho): Pix, crédito automático, detecção de fraudes
   - SAÚDE (verde): Triagem médica, diagnóstico por imagem
   - AGRICULTURA (azul): Monitoramento satelital, precisão de colheita
   - LOGÍSTICA (amarelo): Entregas autônomas, otimização de trânsito

3. MAPA DO BRASIL - Constelação de estrelas conectadas ao cérebro da IA
   - Representa a cobertura nacional
   - Linhas pulsantes mostram fluxo de dados

4. ESTATÍSTICAS RELEVANTES:
   - "Pix: 300M+ transações/dia"
   - "IA Médica: 92% precisão"
   - "Agricultura: 94% eficiência"
   - "Chatbots: 85% atendimento autônomo"

PALETA DE CORES:
- Fundo: Azul escuro (noite tecnológica)
- Circuitos: Ciano branco
- Conexões: Vermelho, verde, azul, amarelo
- Textos: Branco e ciano

ESTILO: Cyberpunk futurista, alta tecnologia integrada ao Brasil
"""
    
    with open('/workspace/77b66668-1133-47bc-8cf5-7fbc3d435b3b/sessions/agent_c06a0b8e-0fd3-4e48-b34a-700e7af23815/ia_brasil_2026.txt', 'w') as f:
        f.write(description)
    print("Descrição da imagem salva como ia_brasil_2026.txt")