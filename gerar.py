# Gera o index.html do site a partir do portfolio.html (que é o arquivo editado).
import io, os
aqui = os.path.dirname(os.path.abspath(__file__))
s = io.open(os.path.join(aqui, 'portfolio.html'), encoding='utf-8').read()
corte = s.index('</style>') + len('</style>')
cabeca, corpo = s[:corte], s[corte:]
cabeca = cabeca.replace('body{background', 'body{margin:0;background', 1)
desc = 'Portfólio de Marcelo Guerra, engenheiro de dados e desenvolvedor fullstack: pipelines, robôs, integrações e painéis com Python, n8n e agentes de IA.'
html = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<meta name="description" content="%s">\n'
        '<meta property="og:title" content="Marcelo Guerra · Engenheiro de dados e desenvolvedor fullstack">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:type" content="website">\n' % (desc, desc)
        + cabeca + '\n</head>\n<body>\n' + corpo.strip() + '\n</body>\n</html>\n')
io.open(os.path.join(aqui, 'index.html'), 'w', encoding='utf-8', newline='\n').write(html)
print('index.html gerado')
