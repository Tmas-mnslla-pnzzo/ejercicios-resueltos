import os
aca = os.path.dirname(os.path.abspath(__file__))
docs = os.path.dirname(aca)
NOMBRE = 'Estudiación Benjamín 5to año 2026'
paginas = {
    'mediciones/temas_diciembre.html': ('temas', '../laboratorio/'),
    'mediciones/ampliacion_alcance.html': ('mediciones', '../laboratorio/'),
    'estatica/resultante_dos_fuerzas.html': ('estatica', '../'),
}
barra = '''<style>.volver{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:4px 12px 0;font-size:14px;color:#5d6b7a}.volver a{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 12px 0 4px;color:#1259b8;font-weight:600;font-size:16px;text-decoration:none}.volver a:hover{text-decoration:underline}.volver a:focus-visible{outline:3px solid #8db8f0;border-radius:6px}</style>
<div class="volver"><a href="../"><svg viewBox="0 0 24 24" style="width:24px;height:24px;margin:0;flex:none;background:none" aria-hidden="true"><path d="M20 12H5M11 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>Volver</a><span>''' + NOMBRE + '</span></div>\n'
for origen, (destino, atras) in paginas.items():
    s = open(os.path.join(docs, origen), encoding='utf-8').read()
    assert s.count('<body>') == 1 and s.count('</title>') == 1
    s = s.replace('<body>', '<body>' + barra.replace('href="../"', 'href="' + atras + '"')).replace('</title>', ' | ' + NOMBRE + '</title>')
    os.makedirs(os.path.join(aca, destino), exist_ok=True)
    open(os.path.join(aca, destino, 'index.html'), 'w', encoding='utf-8').write(s)
os.makedirs(os.path.join(aca, 'laboratorio'), exist_ok=True)
p = open(os.path.join(aca, 'index.html'), encoding='utf-8').read()
cabeza = p[:p.index('<main>')].replace('<title>', '<title>Laboratorio de mediciones eléctricas | ')
estilo = '<style>.volver a{display:inline-flex;background:none;border:0;margin:0}.volver span{display:inline}</style>'
open(os.path.join(aca, 'laboratorio', 'index.html'), 'w', encoding='utf-8').write(cabeza + barra + estilo + '''<main><h1>Laboratorio de mediciones eléctricas</h1>
<a href="../temas/#tema1"><b>1. Patrones de medida</b><span>Contraste de un amperímetro, errores y clase</span></a>
<a href="../temas/#tema2"><b>2. Circuito de medición</b><span>Características, datos a tener en cuenta y elección de instrumentos</span></a>
<a href="../temas/#tema3"><b>3. Alimentación en CC y CA</b><span>Transformador, puente rectificador y lectura de cada instrumento</span></a>
<a href="../temas/#tema4"><b>4. Regulación de tensión y corriente</b><span>Reóstato, potenciómetro y autotrafo</span></a>
<a href="../temas/#tema5"><b>5. Medición de resistencias</b><span>Método técnico y método de cero</span></a>
<a href="../mediciones/"><b>6. Ampliación de alcance</b><span>Voltímetro con resistencia en serie y amperímetro con shunt</span></a>
</main></body></html>
''')
import re, time
v = time.strftime('%Y%m%d%H%M%S')
for d in ['', 'laboratorio', 'temas', 'mediciones', 'estatica']:
    f = os.path.join(aca, d, 'index.html')
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'href="((?:\.\./)?(?:[a-z]+/)?)(?:\?v=\d+)?(#tema\d)?"', lambda m: 'href="' + m[1] + '?v=' + v + (m[2] or '') + '"', s)
    open(f, 'w', encoding='utf-8').write(s)
