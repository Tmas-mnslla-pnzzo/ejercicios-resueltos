import os, re, time

aca = os.path.dirname(os.path.abspath(__file__))
docs = os.path.dirname(aca)
NOMBRE = 'Estudiación Benjamín 5to año 2026'
v = time.strftime('%Y%m%d%H%M%S')

paginas = {
    'mediciones/temas_diciembre.html': ('temas', '../laboratorio/'),
    'mediciones/ampliacion_alcance.html': ('mediciones', '../laboratorio/'),
    'estatica/temas_primer_trimestre.html': ('trimestre', '../estatica/'),
    'estatica/resultante_dos_fuerzas.html': ('resultante', '../estatica/'),
}
menus = {
    '': (NOMBRE, None, [
        ('laboratorio/', 'Laboratorio de mediciones eléctricas', 'Los cinco temas de diciembre y ampliación de alcance'),
        ('estatica/', 'Estática', 'Los ocho temas del 1er trimestre'),
    ]),
    'laboratorio': ('Laboratorio de mediciones eléctricas', '../', [
        ('../temas/#tema1', '1. Patrones de medida', 'Contraste de un amperímetro, errores y clase'),
        ('../temas/#tema2', '2. Circuito de medición', 'Características, datos a tener en cuenta y elección de instrumentos'),
        ('../temas/#tema3', '3. Alimentación en CC y CA', 'Transformador, puente rectificador y lectura de cada instrumento'),
        ('../temas/#tema4', '4. Regulación de tensión y corriente', 'Reóstato, potenciómetro y autotrafo'),
        ('../temas/#tema5', '5. Medición de resistencias', 'Método técnico y método de cero'),
        ('../mediciones/', '6. Ampliación de alcance', 'Voltímetro con resistencia en serie y amperímetro con shunt'),
    ]),
    'estatica': ('Estática, 1er trimestre', '../', [
        ('../trimestre/#tema1', '1. Estática y fuerza', 'Definición, elementos fundamentales y características de una fuerza'),
        ('../trimestre/#tema2', '2. Acción y reacción', 'Fuerzas de contacto entre dos bloques apoyados'),
        ('../trimestre/#tema3', '3. Representación y escalas', 'Forma gráfica y analítica de una fuerza'),
        ('../trimestre/#tema4', '4. Momento estático', 'Brazo, signo y representación vectorial'),
        ('../trimestre/#tema5', '5. Componentes y sumatoria', 'Componentes rectangulares y equilibrio de un cajón'),
        ('../trimestre/#tema6', '6. Fuerzas concurrentes', 'Resultante de tres fuerzas y polígono de fuerzas'),
        ('../trimestre/#tema7', '7. Rigidez y Varignon', 'Hipótesis de rigidez y posición de la resultante en una viga'),
        ('../resultante/', '8. Fuerzas no concurrentes', 'Resultante de dos fuerzas por componentes y con el polígono funicular'),
    ]),
}

def barra(atras):
    return '''<style>.volver{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:4px 12px 0;font-size:14px;color:#5d6b7a}.volver a{display:inline-flex;align-items:center;gap:6px;min-height:44px;margin:0;padding:0 12px 0 4px;background:none;border:0;color:#1259b8;font-weight:600;font-size:16px;text-decoration:none}.volver a:hover{text-decoration:underline}.volver a:focus-visible{outline:3px solid #8db8f0;border-radius:6px}.volver span{display:inline;text-align:right}</style>
<div class="volver"><a href="''' + atras + '''"><svg viewBox="0 0 24 24" style="width:24px;height:24px;margin:0;flex:none;background:none" aria-hidden="true"><path d="M20 12H5M11 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>Volver</a><span>''' + NOMBRE + '</span></div>\n'

ESTILO = 'body{margin:0;background:#f4f6f8;color:#1d2733;font:17px/1.45 system-ui,"Noto Sans",sans-serif}main{max-width:640px;margin:auto;padding:24px 16px}h1{font-size:24px;margin:0 0 16px}main a{display:block;background:#fff;border:1px solid #d5dce3;border-radius:8px;padding:16px;margin-bottom:12px;color:inherit;text-decoration:none}main a:hover,main a:focus-visible{border-color:#1259b8;outline:none}main b{color:#1259b8;font-size:18px}main span{display:block;color:#5d6b7a}'

def guardar(carpeta, s):
    s = re.sub(r'href="((?:\.\./)?(?:[a-z]+/)?)(#tema\d)?"', lambda m: 'href="' + m[1] + '?v=' + v + (m[2] or '') + '"', s)
    os.makedirs(os.path.join(aca, carpeta), exist_ok=True)
    open(os.path.join(aca, carpeta, 'index.html'), 'w', encoding='utf-8').write(s)

for origen, (destino, atras) in paginas.items():
    s = open(os.path.join(docs, origen), encoding='utf-8').read()
    assert s.count('<body>') == 1 and s.count('</title>') == 1
    guardar(destino, s.replace('<body>', '<body>' + barra(atras)).replace('</title>', ' | ' + NOMBRE + '</title>'))

for carpeta, (titulo, atras, items) in menus.items():
    t = titulo if atras is None else titulo + ' | ' + NOMBRE
    tarjetas = '\n'.join(f'<a href="{u}"><b>{a}</b><span>{b}</span></a>' for u, a, b in items)
    guardar(carpeta, f'<!DOCTYPE html>\n<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n<title>{t}</title>\n<style>{ESTILO}</style></head>\n<body>{barra(atras) if atras else ""}<main><h1>{titulo}</h1>\n{tarjetas}\n</main></body></html>\n')
