import os
aca = os.path.dirname(os.path.abspath(__file__))
docs = os.path.dirname(aca)
NOMBRE = 'Estudio Benjamín 5to año'
paginas = {
    'mediciones/temas_diciembre.html': 'temas',
    'mediciones/ampliacion_alcance.html': 'mediciones',
    'estatica/resultante_dos_fuerzas.html': 'estatica',
}
barra = '''<style>.volver{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:4px 12px 0;font-size:14px;color:#5d6b7a}.volver a{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 12px 0 4px;color:#1259b8;font-weight:600;font-size:16px;text-decoration:none}.volver a:hover{text-decoration:underline}.volver a:focus-visible{outline:3px solid #8db8f0;border-radius:6px}</style>
<div class="volver"><a href="../"><svg viewBox="0 0 24 24" style="width:24px;height:24px;margin:0;flex:none;background:none" aria-hidden="true"><path d="M20 12H5M11 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>Volver</a><span>''' + NOMBRE + '</span></div>\n'
for origen, destino in paginas.items():
    s = open(os.path.join(docs, origen), encoding='utf-8').read()
    assert s.count('<body>') == 1 and s.count('</title>') == 1
    s = s.replace('<body>', '<body>' + barra).replace('</title>', ' | ' + NOMBRE + '</title>')
    os.makedirs(os.path.join(aca, destino), exist_ok=True)
    open(os.path.join(aca, destino, 'index.html'), 'w', encoding='utf-8').write(s)
