# Genera el informe HiHeat · diciembre 2026 con el diseño de los informes de octubre y noviembre.
# Datos: Metricool (orgánico IG/FB y público) y Meta Ads (cuenta Vicomer), consultados el 30 dic 2026.
import math, re, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
OCT = open(os.path.join(HERE, '..', 'octubre-2026', 'index.html'), encoding='utf-8').read()

def n(x):  # 1234 -> 1.234
    return f"{x:,.0f}".replace(',', '.')
def pc(x, d=2):
    return f"{x:.{d}f}".replace('.', ',') + '%'
def usd(x):
    return '$' + f"{x:,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
def esc(s):
    return html.escape(s, quote=True)

def delta(cur, prev, pp=False):
    if prev in (None, 0):
        return '<span class="kpi-delta up">Nuevo</span>' if cur else ''
    if pp:
        d = cur - prev
        cls = 'up' if d > 0.005 else 'down' if d < -0.005 else 'flat'
        ar = '▲ +' if d > 0.005 else '▼ ' if d < -0.005 else '– '
        return f'<span class="kpi-delta {cls}">{ar}{d:.2f}pp</span>'.replace('.', ',')
    d = (cur - prev) / prev * 100
    r = round(d)
    cls = 'up' if r > 0 else 'down' if r < 0 else 'flat'
    ar = '▲ +' if r > 0 else '▼ ' if r < 0 else '– '
    return f'<span class="kpi-delta {cls}">{ar}{r}%</span>'

def kpi(label, value, dl='', qual='total', primary=True):
    return (f'<div class="kpi-card{" primary" if primary else ""}"><div class="kpi-label">{label}</div>'
            f'<div class="kpi-value">{value} {dl}</div><div class="kpi-qual">{qual}</div></div>')

# ---------------- DATOS ----------------
# Fechas en hora de Ecuador (Metricool las guarda en UTC: el 16 y el 24 aparecen como 17 y 25).
IG = [
 dict(d='1 Dic 2026', x='1 dic', t='Reel', url='https://www.instagram.com/reel/DgbKvt0KFyM/', img='media/ig-1dic.jpg', v=404, r=306, e=5.556, lk=8, c=4, s=0, sv=5,
      txt='Son las seis y media. El día ya dijo todo lo que tenía que decir y la casa por fin baja el volumen ☕ Ese es el momento de la tarde que es solo tuyo: moler el grano, escuchar la máquina, ver caer el espresso y dejar que el vapor haga lo suyo con la leche. Unos minutos con la S7 de HiHeat y la paz vuelve a subir. Porque no importa cómo haya empezado tu día: siempre puedes terminar la tarde con HiHeat. Y hasta agotar stock, la S7 viene con 4 tazas de regalo. 👉 Comenta CAFÉ.'),
 dict(d='9 Dic 2026', x='9 dic', t='Reel', url='https://www.instagram.com/reel/DgvnCRlhGHL/', img='media/ig-9dic.jpg', v=2460, r=1988, e=6.087, lk=88, c=5, s=21, sv=7,
      txt='En el país del café, la taza de la mañana todavía sale de un frasco 🇪🇨☕ Eso tiene arreglo, y empieza en tu propia cocina. La H9 de HiHeat muele el grano recién en el momento en que lo pides, así que cada taza conserva el aroma que el café ecuatoriano tiene de verdad. Sin cápsulas, sin polvo y sin tener que salir de casa para tomarte un buen espresso o un capuchino. 👉 Comenta CAFÉ H9 y te enviamos toda la información.'),
 dict(d='12 Dic 2026', x='12 dic', t='Carrusel', url='https://www.instagram.com/p/Dg3fcValYq5/', img='media/ig-12dic.jpg', v=1298, r=428, e=9.346, lk=32, c=0, s=3, sv=5,
      txt='Diciembre llena la agenda de reuniones: la familia, las amigas, los compañeros. Y en cada grupo aparece la misma pregunta: ¿qué comemos? 🍕 Este año la respuesta se prepara en casa. Masa estirada a mano, tus ingredientes favoritos y el fuego del horno portátil HiHeat HIO16 🔥 En unos 2 minutos sale una pizza de borde dorado, como la de una pizzería, y tú quedas como un verdadero pizzero frente a todos. Lo armas donde esté la reunión: la cocina, la terraza o el jardín. 👉 Comenta PIZZA HIO16 y te enviamos toda la información.'),
 dict(d='16 Dic 2026', x='16 dic', t='Reel', url='https://www.instagram.com/reel/DhB9OGkBjfh/', img='media/ig-16dic.jpg', v=2337, r=1545, e=2.201, lk=22, c=1, s=6, sv=5,
      txt='Llegan las visitas de diciembre y siempre hay alguien que se pierde la conversación por estar en la cocina, pendiente de la cafetera ☕ Con la cafetera HiHeat H9 ese alguien ya no eres tú. Eliges la bebida en la pantalla y ella muele el grano, prepara y sirve, hasta dos tazas a la vez. Tú te quedas en la sala, con tu taza en la mano y la conversación en su mejor parte 🤎 👉 Comenta CAFÉ H9 y te enviamos toda la información'),
 dict(d='24 Dic 2026', x='24 dic', t='Carrusel', url='https://www.instagram.com/p/DhWk2IWAoHl/', img='media/ig-24dic.jpg', v=150, r=67, e=17.910, lk=7, c=0, s=1, sv=4,
      txt='Esta noche alguien va a entrar sin hacer ruido, va a buscar la galleta de siempre y esta vez se va a encontrar con algo distinto 🎅 Este año dejamos la leche para otro momento. Un café recién salido de la cafetera HiHeat H9, con su crema y su vapor, es nuestra forma de recibir a quien viene de tan lejos, y de quedarnos despiertos un rato más con los nuestros ☕ ¡Feliz Navidad! 🎄 Gracias por dejarnos ser parte de tus mañanas, tus sobremesas y tus pausas este año. Que esta noche venga con abrazos largos, conversaciones que se alargan y momentos que se disfrutan mejor juntos 🤎 👉 Comenta CAFÉ H9 y te enviamos toda la información'),
]
for p in IG:
    p['i'] = p['lk'] + p['c'] + (p['s'] or 0) + p['sv']
# Noviembre completo (1–30 nov), mismas métricas consultadas hoy
IG_NOV = dict(n=5, v=3588, r=2254, e=6.00, i=133, lk=67, c=23, s=14, sv=29, fol=112)

FB = [  # vistas del video, reacciones
 dict(d='1 Dic 2026', x='1 dic', t='Reel', url='https://www.facebook.com/reel/2221028858818100/', im=339, r=None, e=None, re=3, c=0, s=0, img=IG[0]['img'], txt=IG[0]['txt']),
 dict(d='9 Dic 2026', x='9 dic', t='Reel', url='https://www.facebook.com/reel/4494846820755475/', im=270, r=None, e=None, re=0, c=0, s=0, img=IG[1]['img'], txt=IG[1]['txt']),
 dict(d='16 Dic 2026', x='16 dic', t='Reel', url='https://www.facebook.com/reel/2153991185245493/', im=40, r=None, e=None, re=0, c=0, s=0, img=IG[3]['img'], txt=IG[3]['txt']),
 dict(d='24 Dic 2026', x='24 dic', t='Video', url='https://facebook.com/122118029421308537/posts/1209104581645950', im=23, r=None, e=None, re=0, c=0, s=0, img=IG[4]['img'], txt=IG[4]['txt']),
]
for p in FB:
    p['i'] = p['re'] + p['c'] + p['s']
FB_NOV = dict(n=5, im=1376, i=16, re=13, c=3, s=0, fol=35)

# Meta Ads, 1–30 dic, conjuntos de HiHeat (cuenta compartida con iGlace)
ADS = [
 dict(name='RMK 2 · Vieron videos de cafeteras', camp='Remarketing', st='Activo', sp=135.23, im=47891, r=19238, cl=2041, res=448),
 dict(name='HIHEAT CAFÉ · solo WhatsApp', camp='Campaña mixta IG y HH', st='Activo', sp=125.15, im=106123, r=60494, cl=5117, res=546),
 dict(name='Cafetera H9 · solo WhatsApp', camp='Abierto', st='Activo', sp=107.74, im=43240, r=31885, cl=1689, res=317),
 dict(name='Cafeteras H7 · H9 · S7 (IG + Messenger + WhatsApp)', camp='Abierto', st='Activo desde el 9 dic', sp=89.98, im=31851, r=25168, cl=1297, res=413),
 dict(name='RMK 1 · Interactuaron con la marca', camp='Remarketing', st='Pausado el 10 dic', sp=50.22, im=19918, r=6902, cl=572, res=85),
 dict(name='Cafetera H7 · solo WhatsApp', camp='Abierto', st='Pausado el 9 dic', sp=46.47, im=14072, r=9020, cl=460, res=78),
 dict(name='Jovi Navidad · colaboración iGlace × HiHeat', camp='Abierto', st='Activo desde el 15 dic', sp=46.02, im=10958, r=7872, cl=493, res=39),
 dict(name='Cafeteras H7 y H9 · solo WhatsApp', camp='Abierto', st='Pausado el 9 dic', sp=45.93, im=14134, r=10301, cl=530, res=99),
 dict(name='Cafetera S7 · solo WhatsApp', camp='Abierto', st='Pausado el 9 dic', sp=44.16, im=15829, r=10502, cl=761, res=71),
]
NOV_ADS = dict(sp=635.16, res=1300)   # las dos campañas de HiHeat de noviembre

# ---------------- SECCIONES ----------------
def chart(cid, posts, key, label, color, fmt):
    vals = [p[key] or 0 for p in posts]
    mx = max(vals) or 1
    raw = mx * 1.2
    step = 10 ** math.floor(math.log10(raw / 5))
    for m in (1, 2, 2.5, 5, 10):
        if raw / 5 <= m * step:
            step = m * step; break
    top = step * 5
    ys = ''.join(f'<span>{fmt(top - k*step) if key=="e" else n(top - k*step)}</span>' for k in range(6))
    bars = ''
    for p, v in zip(posts, vals):
        h = v / top * 100
        shown = fmt(v) if key == 'e' else n(v)
        t = esc(p['txt'][:50]) + ('…' if len(p['txt']) > 50 else '')
        bars += (f'<a class="cc-col" href="{p["url"]}" target="_blank" rel="noopener" title="{t} · {p["x"]} · {label}: {shown}">'
                 f'<span class="cc-bar" style="height:{h:.2f}%;background:{color};"><span class="cc-val">{shown}</span></span></a>')
    xs = ''.join(f'<span>{p["x"]}</span>' for p in posts)
    return (f'<div class="css-chart" id="{cid}"><div class="cc-plot"><div class="cc-y">{ys}</div>'
            f'<div class="cc-area"><div class="cc-grid"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="cc-bars">{bars}</div></div>'
            f'</div><div class="cc-x">{xs}</div></div>')

def epct_axis(v): return (f"{v:.2f}".rstrip('0').rstrip('.') ).replace('.', ',') + '%'

def post_card(p, net, badge=''):
    media = f'<a class="post-card-media" href="{p["url"]}" target="_blank" rel="noopener"><img src="{p["img"]}" alt=""></a>'
    if net == 'ig':
        st = [('Visualizaciones', n(p['v'])), ('Alcance', n(p['r'])), ('Interacciones', p['i']), ('Engagement', pc(p['e'])),
              ('Me gusta', p['lk']), ('Comentarios', p['c']), ('Compartidos', '—' if p['s'] is None else p['s']), ('Guardados', p['sv'])]
    else:
        st = [('Vistas del video', n(p['im'])), ('Interacciones', p['i']), ('Reacciones', p['re']), ('Comentarios', p['c']), ('Compartidos', p['s'])]
    stats = ''.join(f'<div class="post-stat">{a} <span>{b}</span></div>' for a, b in st)
    b = f'<span class="top-metric-badge">{badge}</span>' if badge else ''
    return (f'<div class="post-card">{media}<div class="post-card-body"><div class="post-card-top"><div class="post-meta">'
            f'<span class="type-badge">{p["t"]}</span><span class="post-date">{p["d"]}</span>{b}</div>'
            f'<a class="post-link" href="{p["url"]}" target="_blank" rel="noopener">Ver post →</a></div>'
            f'<div class="post-content">{esc(p["txt"])}</div><div class="post-stats">{stats}</div></div></div>')

ig_tot = dict(v=sum(p['v'] for p in IG), r=sum(p['r'] for p in IG), i=sum(p['i'] for p in IG),
              e=sum(p['e'] for p in IG)/len(IG), lk=sum(p['lk'] for p in IG), c=sum(p['c'] for p in IG),
              s=sum(p['s'] or 0 for p in IG), sv=sum(p['sv'] for p in IG))
fb_tot = dict(im=sum(p['im'] for p in FB), i=sum(p['i'] for p in FB), re=sum(p['re'] for p in FB),
              c=sum(p['c'] for p in FB), s=sum(p['s'] for p in FB))
assert ig_tot['v'] == 6649 and ig_tot['r'] == 4334 and ig_tot['i'] == 224
IG_FOL = 180; FB_FOL = 47

PERIOD = '01 Dic 2026 – 30 Dic 2026'

tsp = sum(a['sp'] for a in ADS); tim = sum(a['im'] for a in ADS); tr = sum(a['r'] for a in ADS)
tcl = sum(a['cl'] for a in ADS); tres = sum(a['res'] for a in ADS)
two = [a for a in ADS if a['camp'] != 'Campaña mixta IG y HH']
two_sp = sum(a['sp'] for a in two); two_res = sum(a['res'] for a in two)
assert round(tsp, 2) == 690.90 and tres == 2096

resumen = f'''
<section class="section-block" id="week">
  <div class="section-title">Resumen</div>
  <div class="section-sub">{PERIOD}</div>
  <div style="font-size:12px;color:var(--faint);margin:-14px 0 10px;line-height:1.5;max-width:660px;">Estas cifras cubren los posts que publicaste en diciembre (datos orgánicos), consultados el 30 de diciembre. El carrusel de Navidad lleva solo 6 días publicado y todavía puede sumar. Las cifras de noviembre se volvieron a consultar hoy, por eso no coinciden con el informe anterior: los posts siguen sumando vistas después de su mes.</div>
  <div style="font-size:12px;color:var(--muted);margin:0 0 18px;">Comparado con 01 Nov 2026 – 30 Nov 2026</div>
  <div class="insight-cards" style="grid-template-columns:repeat(2,1fr);">
    <div class="insight-card ic-good">
      <div class="hl-label hl-good">✓ Lo que funciona</div>
      <p style="margin:0;font-size:13px;line-height:1.6;">El alcance de los posts casi se duplicó: <strong>4.334 personas</strong> (+92%) y 6.649 vistas (+85%). El reel de la H9 con Nico fue la pieza del mes (1.988 de alcance, 121 interacciones). La cuenta sumó <strong>+180 seguidores</strong>, su mejor mes, y la pauta trajo <strong>2.096 conversaciones a $0,33</strong>. Según el CRM, el canal digital cerró <strong>5 ventas por $3.580 sin IVA</strong>: 5,18 veces lo invertido en pauta.</p>
    </div>
    <div class="insight-card ic-improve">
      <div class="hl-label hl-improve">⚠ A mejorar</div>
      <p style="margin:0;font-size:13px;line-height:1.6;">Del plan salieron 4 de 6 piezas: no se publicaron «Nivel de paz» con la H7 y la H9 ni el reel del horno, y solo se registró <strong>1 de las 6 historias</strong>. Los comentarios bajaron de 23 a 10: las piezas llegaron a más gente, pero conversaron menos.</p>
    </div>
  </div>
  <input type="radio" name="tg-week" id="rw-0" class="tabs-radio" checked>
  <input type="radio" name="tg-week" id="rw-1" class="tabs-radio">
  <div class="ctab-bar" style="margin-top:28px;">
    <label class="tab-btn" for="rw-0">Instagram</label>
    <label class="tab-btn" for="rw-1">Facebook</label>
  </div>
  <div class="comp-panel" id="panel-week-ig">
    <div class="net-head"><span class="net-dot net-ig"></span><span class="net-name">Instagram</span></div>
    <div class="kpi-grid kpi-grid-5" style="margin-bottom:12px;">{kpi('Contenido', len(IG), delta(len(IG), IG_NOV['n']))}{kpi('Vistas de posts', n(ig_tot['v']), delta(ig_tot['v'], IG_NOV['v']))}{kpi('Alcance de posts', n(ig_tot['r']), delta(ig_tot['r'], IG_NOV['r']))}{kpi('Tasa de engagement', pc(ig_tot['e']), delta(ig_tot['e'], IG_NOV['e'], True), 'media/post')}{kpi('Balance seguidores', '+' + str(IG_FOL), delta(IG_FOL, IG_NOV['fol']))}</div>
    <div class="group-sublabel">Interacciones</div>
    <div class="kpi-grid kpi-grid-4">{kpi('Me gusta', ig_tot['lk'], delta(ig_tot['lk'], IG_NOV['lk']), primary=False)}{kpi('Comentarios', ig_tot['c'], delta(ig_tot['c'], IG_NOV['c']), primary=False)}{kpi('Compartidos', ig_tot['s'], delta(ig_tot['s'], IG_NOV['s']), primary=False)}{kpi('Guardados', ig_tot['sv'], delta(ig_tot['sv'], IG_NOV['sv']), primary=False)}</div>
    <div class="aud-note">La tasa de engagement media sube por el carrusel de Navidad (17,91% sobre solo 67 personas). Sin él, la media de diciembre es 5,80%.</div>
  </div>
  <div class="comp-panel" id="panel-week-fb">
    <div class="net-head"><span class="net-dot net-fb"></span><span class="net-name">Facebook</span></div>
    <div class="kpi-grid kpi-grid-4" style="margin-bottom:12px;">{kpi('Contenido', len(FB), delta(len(FB), FB_NOV['n']))}{kpi('Vistas de posts', n(fb_tot['im']), delta(fb_tot['im'], FB_NOV['im']))}{kpi('Interacciones', fb_tot['i'], delta(fb_tot['i'], FB_NOV['i']))}{kpi('Balance seguidores', '+' + str(FB_FOL), delta(FB_FOL, FB_NOV['fol']))}</div>
    <div class="aud-note">Facebook ya no entrega el alcance de los reels, así que aquí se muestran las vistas del video. El carrusel de la pizza (12 dic) no llegó a publicarse en Facebook por un error de Meta, y el de Navidad se publicó como un solo video.</div>
  </div>
</section>
'''

def net_panel(pid, net, posts, metrics, color, badges, insights):
    radios = ''.join(f'<input type="radio" name="mtg-{net}" id="mt-{net}-{k}" class="tabs-radio"{" checked" if k==0 else ""}>' for k in range(len(metrics)))
    tabs = ''.join(f'<label class="metric-tab-btn" for="mt-{net}-{k}">{m[1]}</label>' for k, m in enumerate(metrics))
    charts = ''.join(chart(f'cc-{net}-{k}', posts, m[0], m[1], color, epct_axis if m[0]=='e' else None) for k, m in enumerate(metrics))
    order = sorted(posts, key=lambda p: -(p['v'] if net == 'ig' else p['im']))
    cards = ''.join(post_card(p, net, badges.get(p['x'], '')) for p in order)
    name = 'Instagram' if net == 'ig' else 'Facebook'
    return f'''
  <div class="tab-panel" id="{pid}">
    <div class="net-head"><span class="net-dot net-{net}"></span><span class="net-name">{name}</span></div>
    <div class="chart-wrap">{radios}<div class="metric-tabs">{tabs}</div>{charts}
      <div class="chart-caption">Cada barra es una publicación del periodo, en su fecha — haz clic para abrirla.</div>
    </div>
    <div class="subsection-label">Todos los posts del periodo</div>
    <div class="post-grid">{cards}</div>
    <div class="subsection-label">Insights</div>
    <div class="insights-box insights-box-{net}"><ul>{''.join(f'<li>{x}</li>' for x in insights)}</ul></div>
  </div>'''

ig_ins = [
 'El reel de la H9 con Nico fue la pieza más fuerte del mes: <strong>1.988 personas, 121 interacciones y 21 compartidos</strong>, más que todos los compartidos de noviembre juntos (14). El 9 de diciembre, el día que salió, la cuenta sumó <strong>20 seguidores</strong>, su mejor día del mes. Un dato que sorprende sobre el país (el café de frasco en el país del café) hace que la gente lo mande.',
 'El reel de la cafetera vieja contra la H9 (16 dic) fue el más visto después del de Nico (2.337 vistas y 1.545 de alcance), pero tuvo el engagement más bajo del mes: <strong>2,20% y un solo comentario</strong>. Llegó lejos, pero la gente lo miró y siguió de largo.',
 'El carrusel de videos del horno HIO16 (12 dic) fue el mejor carrusel de los dos últimos meses: <strong>9,35% de engagement y 32 me gusta</strong>, frente a 5,64% y 2,78% de los carruseles de noviembre. Le faltó el comentario: ninguno, pese al «Comenta PIZZA HIO16».',
 'La cuenta pasó de <strong>2.034 a 2.214 seguidores (+180)</strong>, frente a +112 en noviembre. El ritmo se aceleró en la semana del reel de Nico (+59 entre el 8 y el 12 de diciembre) y bajó después del 20, con las fiestas.',
 'Los comentarios bajaron de 23 a 10. En diciembre la conversación se fue al WhatsApp por la pauta (2.096 chats), así que el comentario en el post ya no es la mejor medida de interés.',
]
fb_ins = [
 'La página sumó <strong>672 vistas</strong> con 4 piezas y <strong>3 reacciones</strong> en todo el mes. Cerró en 649 seguidores (+47, frente a +35 en noviembre): el crecimiento llega por la pauta, no por el contenido orgánico.',
 'Los dos carruseles del mes fallaron en Facebook con el mismo error de Meta (error 500): Facebook no acepta bien un carrusel que lleva videos o mezcla foto y video. El de la pizza no salió, y el de Navidad se volvió a subir como un solo video.',
 'El reel que más rindió en Facebook fue «Nivel de paz» con la S7 (339 vistas), no el de Nico. Puede ser porque es un reel sin voz, que se entiende con el sonido apagado: los reels con voz rindieron más en Instagram.',
]

posts_sec = f'''
<section class="section-block" id="month">
  <div class="section-title">Análisis de posts</div>
  <div class="section-sub">{PERIOD}</div>
  <input type="radio" name="tg-month" id="rm-0" class="tabs-radio" checked>
  <input type="radio" name="tg-month" id="rm-1" class="tabs-radio">
  <div class="tab-bar">
    <label class="tab-btn" for="rm-0">Instagram</label>
    <label class="tab-btn" for="rm-1">Facebook</label>
  </div>
  {net_panel('tab-ig', 'ig', IG, [('v','Visualizaciones'),('r','Alcance'),('i','Interacciones'),('e','Tasa de engagement')], '#F5A8D8',
             {'9 dic':'🏆 Top views · reach · interactions', '12 dic':'🏆 Mejor carrusel', '24 dic':'🏆 Top engagement'}, ig_ins)}
  {net_panel('tab-fb', 'fb', FB, [('im','Vistas'),('i','Interacciones')], '#9FB4F5',
             {'1 dic':'🏆 Top views'}, fb_ins)}
</section>
'''

# ---- Público ----
AGES = ['18-24','25-34','35-44','45-54','55-64','65+']
M = {'18-24':36,'25-34':344,'35-44':581,'45-54':264,'55-64':113,'65+':53}
F = {'18-24':13,'25-34':127,'35-44':239,'45-54':184,'55-64':82,'65+':31}
mx = max(M.values())
bars = ''.join(f'''<div class="aud-bar-group"><div class="aud-bar-pair"><div class="aud-bar m" style="height:{M[a]/mx*100:.0f}%;"></div><div class="aud-bar f" style="height:{F[a]/mx*100:.0f}%;"></div></div><div class="aud-bar-age">{a}</div></div>''' for a in AGES)
mt, ft = sum(M.values()), sum(F.values())
def rows(lst):
    return ''.join(f'<div class="aud-row"><div class="aud-row-label">{c}</div><div class="aud-row-track"><div class="aud-row-fill" style="width:{v/lst[0][1]*100 if v==lst[0][1] else 2:.0f}%;"></div></div><div class="aud-row-pct">{str(v).replace(".", ",")}%</div></div>' for c, v in lst)
aud = f'''
<section class="section-block" id="audience">
  <div class="section-title">Público</div>
  <div class="section-sub">Datos demográficos de tus seguidores</div>
  <input type="radio" name="tg-aud" id="ra-0" class="tabs-radio" checked>
  <input type="radio" name="tg-aud" id="ra-1" class="tabs-radio">
  <div class="ctab-bar">
    <label class="tab-btn" for="ra-0">Instagram</label>
    <label class="tab-btn" for="ra-1">Facebook</label>
  </div>
  <div class="comp-panel" id="panel-aud-ig">
    <div class="net-head"><span class="net-dot net-ig"></span><span class="net-name">Instagram</span></div>
    <div class="aud-grid">
      <div class="aud-card">
        <div class="kpi-label">Seguidores</div>
        <div class="aud-followers-value">2.214</div>
        <div class="group-sublabel" style="margin-top:14px;">Edad y sexo</div>
        <div class="aud-bars">{bars}</div>
        <div class="aud-legend"><span><i class="dot-m"></i>Hombres {pc(mt/(mt+ft)*100,1)}</span><span><i class="dot-f"></i>Mujeres {pc(ft/(mt+ft)*100,1)}</span></div>
      </div>
      <div class="aud-card">
        <div class="aud-list"><div class="aud-list-title">Principales países</div>{rows([('Ecuador',98.5),('Estados Unidos',0.4),('Colombia',0.3),('España',0.3),('Venezuela',0.1)])}</div>
      </div>
    </div>
    <div class="aud-note">Seguidores al 29 de diciembre. El grupo más grande sigue siendo el de hombres de 35 a 44 años (26% de la cuenta), y el de mujeres de 45 a 54 creció más que el resto (de 171 a 184). 143 seguidores no reportan género y no entran en el porcentaje.</div>
  </div>
  <div class="comp-panel" id="panel-aud-fb">
    <div class="net-head"><span class="net-dot net-fb"></span><span class="net-name">Facebook</span></div>
    <div class="aud-grid">
      <div class="aud-card">
        <div class="kpi-label">Seguidores</div>
        <div class="aud-followers-value">649</div>
      </div>
      <div class="aud-card">
        <div class="aud-list"><div class="aud-list-title">Principales países</div>{rows([('Ecuador',97.8),('México',0.5),('Colombia',0.5),('Perú',0.2),('Chile',0.2),('Venezuela',0.2)])}</div>
      </div>
    </div>
    <div class="aud-note">Facebook no publica el detalle de edad y género de la página: solo se muestran países.</div>
  </div>
</section>
'''

# ---- Publicidad ----
trs = ''.join(f'<tr><td>{a["name"]}<br><span style="color:var(--faint);font-size:11px;">{a["st"]}</span></td><td>{a["camp"]}</td><td>{usd(a["sp"])}</td><td>{n(a["im"])}</td><td>{n(a["r"])}</td><td>{n(a["cl"])}</td><td>{pc(a["cl"]/a["im"]*100)}</td><td>{n(a["res"])}</td><td>{usd(a["sp"]/a["res"])}</td></tr>' for a in ADS)
CAMBIOS = [
 ('9 dic', 'Se ordenó la pauta en dos campañas: <strong>público abierto</strong> (Instagram, Messenger y WhatsApp, porque los chats empiezan en Instagram aunque la venta se cierre en WhatsApp) y <strong>remarketing</strong> solo por WhatsApp, para quien ya conoce la marca. La S7, la H7 y la H7/H9, que corrían con un solo anuncio cada una, se juntaron en un conjunto abierto con 6 anuncios. Los públicos de remarketing pasaron de 365 a 90 días.'),
 ('10 dic', 'Al conjunto de la H9 se le quitaron los intereses de pizza. Y para no pasar el presupuesto del mes de las dos marcas, HiHeat bajó de $35 a $11 diarios: se pausaron el remarketing 1 y el conjunto de la H9.'),
 ('11 dic', 'Se reactivó el conjunto de la H9 para que corra el reel de Nico con la página de HiHeat.'),
 ('15 dic', 'Entró el anuncio de Jovi en colaboración con iGlace ($3 diarios, solo como anuncio). Para pagarlo sin subir el gasto, la H9 bajó a $2 y se pausó el reel «Best Season», que solo compraba vistas.'),
 ('17 dic', 'El reel de la cafetera vieja contra la H9 entró a los tres conjuntos de la H9, con un mensaje de bienvenida propio de la H9 (precio, información y detalles).'),
]
cambios = ''.join(f'<li><strong>{d}:</strong> {t}</li>' for d, t in CAMBIOS)
ads = f'''
<section class="section-block" id="ads">
  <div class="section-title">Publicidad</div>
  <div class="section-sub">Campañas de Meta Ads (Facebook e Instagram) · {PERIOD}</div>
  <div class="kpi-grid kpi-grid-6" style="margin-bottom:22px;">{kpi('Conjuntos', len(ADS), qual='5 activos al cierre')}{kpi('Inversión total', usd(tsp))}{kpi('Impresiones', n(tim))}{kpi('Clics', n(tcl))}{kpi('Conversaciones', n(tres))}{kpi('Costo por conversación', usd(tsp/tres), qual='promedio')}</div>
  <div class="table-wrap"><table class="comp-table"><thead><tr><th>Conjunto</th><th>Campaña</th><th>Inversión</th><th>Impresiones</th><th>Alcance</th><th>Clics</th><th>CTR</th><th>Conversaciones</th><th>Costo/conversación</th></tr></thead><tbody>{trs}</tbody></table></div>
  <div class="subsection-label" style="margin-top:20px;">Qué se cambió en la pauta</div>
  <div class="insights-box insights-box-ads"><ul>{cambios}</ul></div>
  <div class="subsection-label" style="margin-top:20px;">Insights</div>
  <div class="insights-box insights-box-ads"><ul>
    <li><strong>Costo más bajo con el mismo tipo de campaña:</strong> las dos campañas de HiHeat (abierto y remarketing) sumaron {usd(two_sp)} y {n(two_res)} conversaciones, a <strong>{usd(two_sp/two_res)}</strong> cada una. En noviembre fueron $635,16 y 1.300 conversaciones a $0,49: <strong>un 25% menos por chat</strong> y 250 chats más con menos inversión.</li>
    <li><strong>«¿S7 o H7?» volvió a ser el mejor anuncio:</strong> entre sus cinco versiones trajo <strong>885 conversaciones a $0,28</strong>, y a <strong>$0,20</strong> tanto en el público abierto como en el remarketing de quienes vieron videos. Es el mismo reel que tuvo el mejor engagement orgánico de noviembre.</li>
    <li><strong>La H9:</strong> el reel de funciones personalizadas trajo 305 conversaciones a $0,33 y el de Nico, 49 al mismo costo con solo $16 de inversión. El de la cafetera vieja casi no recibió entrega (unos $5): Meta concentra el presupuesto en el anuncio que ya funciona.</li>
    <li><strong>El anuncio de Jovi en colaboración</strong> fue el más caro del mes: 39 conversaciones a <strong>$1,18</strong>, casi cuatro veces el promedio. Sirvió para mostrar las dos marcas juntas, pero no como anuncio de mensajes.</li>
    <li><strong>HIHEAT CAFÉ</strong> corre dentro de la campaña que se arma con iGlace, pero solo anuncia cafeteras HiHeat, por eso este mes se cuenta aquí (en noviembre la campaña mixta quedó fuera). Trajo 546 conversaciones a $0,23.</li>
    <li><strong>Presupuesto del mes:</strong> la cuenta que comparten iGlace y HiHeat lleva $1.343,49 al 30 de diciembre. Con el último día cerrará cerca de $1.380, unos $35 sobre el tope de $1.345, porque el 11 de diciembre se decidió mantener activo el conjunto de la H9 para que corriera el reel de Nico. Fuera de esta tabla queda el reel «Best Season» de las dos marcas ($9,30, solo vistas).</li>
  </ul></div>
</section>
'''

# ---- Ventas (CRM del canal digital) contra pauta ----
# CRM: hoja «VICOMER_CRM_Canal_Digital» (registro de ventas del canal digital), leída el 30 dic 2026.
# Venta neta = total con IVA / 1,15. Pauta: conjuntos de HiHeat en Meta Ads por mes (diciembre = tabla de Publicidad).
MESES = [  # mes, inversión pauta, ventas (pedidos), unidades por producto, total facturado con IVA
 ('Junio', 402.55, 7, 'Horno HIO16 ×5 · H9 ×2 · H7 ×1', 5792),
 ('Julio', 616.89, 7, 'Horno HIO16 ×4 · H7 ×3', 4743),
 ('Agosto', 701.26, 10, 'Horno HIO16 ×6 · H9 ×3 · S7 ×1', 6937),
 ('Septiembre', 785.48, 8, 'Horno HIO16 ×3 · H7 ×2 · H9 ×2 · S7 ×1', 6103),
 ('Octubre', 797.04, 3, 'H9 ×2 · H7 ×2', 3896),
 ('Noviembre', 787.54, 1, 'H7 ×1', 849),
 ('Diciembre', round(tsp, 2), 5, 'H9 ×2 · S7 ×2 · H7 ×1', 4117),
]
def roas_s(x): return f'{x:.2f}'.replace('.', ',') + ' veces'
vrows = ''
for m, s, nv, prod, fac in MESES:
    net = fac / 1.15
    cls = ' style="background:rgba(245,168,216,.18);font-weight:600;"' if m == 'Diciembre' else ''
    vrows += f'<tr{cls}><td>{m}</td><td>{usd(s)}</td><td>{nv}</td><td style="text-align:left;">{prod}</td><td>{usd(net)}</td><td>{roas_s(net/s)}</td><td>{usd(s/nv)}</td><td>{pc(s/net*100,1)}</td></tr>'
T_s = sum(x[1] for x in MESES); T_n = sum(x[2] for x in MESES); T_net = sum(x[4] for x in MESES) / 1.15
vrows += f'<tr style="font-weight:700;"><td>Total</td><td>{usd(T_s)}</td><td>{T_n}</td><td></td><td>{usd(T_net)}</td><td>{roas_s(T_net/T_s)}</td><td>{usd(T_s/T_n)}</td><td>{pc(T_s/T_net*100,1)}</td></tr>'
D_net = 4117 / 1.15; D_s = round(tsp, 2)
def roi_row(mg):
    g = D_net * mg; r = (g - D_s) / D_s * 100
    gs = T_net * mg; rs = (gs - T_s) / T_s * 100
    return f'<tr><td>{int(mg*100)}%</td><td>{usd(g - D_s)}</td><td>{pc(r,0)}</td><td>{usd(gs - T_s)}</td><td>{pc(rs,0)}</td></tr>'
roi_tab = ''.join(roi_row(m) for m in (0.25, 0.35, 0.45))
ventas = f'''
<section class="section-block" id="ventas">
  <div class="section-title">Ventas y retorno del canal digital</div>
  <div class="section-sub">Ventas registradas en el CRM del canal digital contra la inversión en pauta de HiHeat</div>
  <div style="font-size:12px;color:var(--faint);margin:-14px 0 18px;line-height:1.5;max-width:700px;">El CRM es la hoja donde el equipo de ventas registra cada venta que entra por WhatsApp o Instagram. Aquí se toma la venta sin IVA, porque el IVA no es ingreso de ViCOMER. El CRM no anota de qué anuncio o publicación llegó cada cliente, así que el retorno se calcula sobre todas las ventas del canal digital, que llegan por la pauta y por el contenido orgánico juntos.</div>
  <div class="kpi-grid kpi-grid-5" style="margin-bottom:22px;">{kpi('Ventas en diciembre', '5', qual='5 cafeteras')}{kpi('Venta sin IVA', usd(D_net), qual=usd(4117) + ' con IVA')}{kpi('Retorno de la pauta', roas_s(D_net/D_s), qual='venta por cada $1 invertido')}{kpi('Pauta por venta', usd(D_s/5), qual='inversión ÷ ventas')}{kpi('Chats por venta', n(round(tres/5)), qual=f'{n(tres)} conversaciones, 5 ventas')}</div>
  <div class="table-wrap"><table class="comp-table"><thead><tr><th>Mes</th><th>Pauta HiHeat</th><th>Ventas</th><th style="text-align:left;">Qué se vendió</th><th>Venta sin IVA</th><th>Retorno</th><th>Pauta por venta</th><th>Pauta / venta</th></tr></thead><tbody>{vrows}</tbody></table></div>
  <div class="aud-note">El CRM empezó a usarse el 11 de junio. La pauta de cada mes suma los conjuntos de HiHeat en Meta Ads, incluido HIHEAT CAFÉ de la campaña que se comparte con iGlace; no incluye el reel «Best Season» de las dos marcas ni el fee de la agencia o la producción.</div>
  <div class="subsection-label" style="margin-top:20px;">¿Cuánto deja la pauta? Depende del margen</div>
  <div style="font-size:12.5px;color:var(--muted);margin:0 0 10px;line-height:1.6;max-width:700px;">El retorno de arriba compara ventas con pauta. Para saber cuánto gana ViCOMER hay que restar lo que le cuesta cada cafetera, un dato que no tenemos. Esta tabla muestra el resultado con tres márgenes posibles: <strong>la pauta se paga sola con cualquier margen bruto mayor a {pc(D_s/D_net*100,0)}</strong> en diciembre ({pc(T_s/T_net*100,0)} en todo el semestre).</div>
  <div class="table-wrap"><table class="comp-table"><thead><tr><th>Si el margen bruto fuera</th><th>Ganancia después de pauta · dic</th><th>Retorno real · dic</th><th>Ganancia después de pauta · jun–dic</th><th>Retorno real · jun–dic</th></tr></thead><tbody>{roi_tab}</tbody></table></div>
  <div class="subsection-label" style="margin-top:20px;">Insights</div>
  <div class="insights-box insights-box-ads"><ul>
    <li><strong>Diciembre recuperó el retorno:</strong> 5 ventas y {usd(D_net)} sin IVA contra {usd(D_s)} de pauta, es decir <strong>{roas_s(D_net/D_s)}</strong> lo invertido. En noviembre hubo una sola venta y la pauta costó más de lo que se vendió (0,94 veces).</li>
    <li><strong>El cuello de botella está después del chat:</strong> la pauta trajo {n(tres)} conversaciones y se cerraron 5 ventas, una por cada {n(round(tres/5))} chats. El costo por conversación bajó a $0,33, pero el chat barato no sirve si no se cierra: hay que revisar con ventas qué preguntan los clientes, cuánto tardan en recibir respuesta y en qué punto se caen.</li>
    <li><strong>El horno HIO16 dejó de venderse cuando dejó de anunciarse:</strong> entre junio y septiembre se vendieron 18 hornos mientras corrían sus anuncios de mensajes (unos $1.160 de pauta, cerca de $64 por horno). Esos anuncios se apagaron en septiembre y desde octubre no hay ni una venta del horno. Es el producto que mejor respondió a la pauta en el semestre.</li>
    <li><strong>Las cafeteras se venden en diciembre:</strong> las 5 ventas del mes fueron cafeteras (2 H9, 2 S7 y 1 H7), 3 de ellas entre el 22 y el 28 de diciembre. La H9 cierra con el ticket más alto ($1.099).</li>
    <li><strong>En el semestre:</strong> {usd(T_s)} de pauta y {T_n} ventas por {usd(T_net)} sin IVA, un retorno de <strong>{roas_s(T_net/T_s)}</strong>. La pauta equivale al {pc(T_s/T_net*100,0)} de lo vendido.</li>
  </ul></div>
</section>
'''

def rec(badges, title, chip, body, idea=None):
    b = ''.join(f'<span class="platform-badge badge-{x}">{"Instagram" if x=="ig" else "Facebook"}</span>' for x in badges)
    i = f'<div class="rec-idea"><strong>Idea:</strong> {idea}</div>' if idea else ''
    return f'<div class="rec-card"><div class="rec-top">{b}<span class="rec-title">{title}</span><span class="data-chip">{chip}</span></div><div class="rec-body">{body}</div>{i}</div>'

recos = f'''
<section class="section-block" id="recos">
  <div class="section-title">Recomendaciones</div>
  <div class="section-sub">Basado en tus datos de HiHeat · {PERIOD}</div>
  {rec(['ig','fb'], 'Vuelve a anunciar el horno HIO16', '18 hornos vendidos jun–sep; 0 desde que se apagó su anuncio',
       'El horno fue el producto que mejor respondió a la pauta: unos $64 de anuncios por cada horno vendido. Sus anuncios de mensajes se apagaron en septiembre y las ventas del horno pararon con ellos. Enero y febrero son meses de playa, terraza y reuniones, buen momento para volver.',
       'Reactivar en enero un conjunto solo para el horno, con el carrusel de videos de la pizza del 12 de diciembre (9,35% de engagement) como anuncio y $3 diarios para empezar.')}
  {rec(['ig','fb'], 'Anota en el CRM de dónde llegó cada venta', '1 venta por cada 419 chats',
       'Hoy el CRM dice si la venta entró por WhatsApp o Instagram, pero no qué anuncio o publicación trajo al cliente ni cuántos chats quedaron sin cerrar. Sin ese dato no se puede saber qué anuncio vende de verdad, solo cuál trae chats baratos.',
       'Agregar al CRM dos columnas: «Llegó por» (el anuncio o post, que se ve en el primer mensaje del chat) y «Estado» de cada chat (preguntó precio, cotizado, compró, no respondió). Con un mes de datos se puede pasar presupuesto al anuncio que más vende.')}
  {rec(['ig'], 'Repite la fórmula del reel de Nico: un dato del país que sorprende', '1.988 de alcance, 121 interacciones, 21 compartidos',
       'El reel que más lejos llegó no explicó funciones: contó algo que el público no sabía de su propio país y la H9 apareció como la respuesta. Eso es lo que la gente comparte. Los reels que solo describen la máquina se quedan en la mitad de ese alcance.',
       'Para enero, otro reel con Nico o con un barista y un dato propio: cuánto gasta al año una familia en café de cafetería, o cuántos días dura el aroma de un grano ya molido. Mismo cierre «Comenta CAFÉ H9».')}
  {rec(['ig','fb'], 'Haz la versión H9 de «¿S7 o H7?»', '885 conversaciones a $0,28; $0,20 en sus mejores conjuntos',
       'Por segundo mes, el anuncio que hace elegir entre dos máquinas según cómo vive cada uno su café es el más barato de la cuenta. Hoy la H9 se anuncia con reels de funciones, que cuestan $0,33. Una versión que la ponga a elegir le daría a la H9 el formato que mejor funciona.',
       '«¿Preparas para ti o para todos?»: la H7 para la mañana de uno, la H9 para la casa llena de visitas, con cierre «Comenta H7 o H9». Grabarlo en enero y probarlo en el remarketing.')}
  {rec(['ig','fb'], 'Prueba los anuncios nuevos en un conjunto propio', '4 de los 6 anuncios del conjunto abierto gastaron menos de $2',
       'Cuando un anuncio ya funciona, Meta le da casi todo el presupuesto y los nuevos no llegan a probarse: el espresso martini, el Latte de lunes y el carrusel de la H7 recibieron centavos, y el reel de la cafetera vieja unos $5. Así no se sabe si sirven.',
       'Un conjunto pequeño de prueba ($3 diarios por 5 días) solo con los anuncios nuevos. El que baje de $0,40 por conversación pasa al conjunto principal.')}
  {rec(['ig'], 'Vuelve a las historias', '1 de 6 historias planeadas',
       'Diciembre tenía seis historias en el plan (la cuenta regresiva de la S7, la encuesta «¿S7 o H7?», la llegada de la H7 y la H9, el detrás de cámara de la pizza, la fecha límite de envío y el saludo) y solo salió el saludo de Navidad. Las historias son donde quien ya sigue a la marca ve las promociones y escribe.',
       'Para enero, dos historias por semana programadas desde el inicio del mes junto con el feed, con sticker de enlace a WhatsApp.')}
  {rec(['fb'], 'En Facebook, un solo video en lugar de carruseles con video', 'Los 2 carruseles del mes fallaron en Facebook',
       'Meta rechaza en Facebook los carruseles que llevan videos o mezclan foto y video (error 500): el de la pizza no salió y el de Navidad hubo que volver a subirlo. En Instagram sí funcionan.',
       'Cada carrusel con video se programa en Instagram como carrusel, y en Facebook como un solo video con las mejores tomas.')}
</section>
'''

# ---- Plan vs publicado ----
def calrow(day, dd, fmt, piece, sub, chip, chipcls):
    f = 'car' if fmt in ('Carrusel', 'Historia') else 'reel'
    return f'<div class="ide-cal-row"><div class="ide-date"><small>{day}</small>{dd}</div><div><span class="ide-fmt ide-fmt-{f}">{fmt}</span></div><div class="ide-piece">{piece}<small>{sub}</small></div><div class="ide-role">&nbsp;</div><span class="ide-chip {chipcls}">{chip}</span></div>'
cal = ''.join([
 calrow('lun', '1 dic', 'Reel', '«Nivel de paz» con la S7 (cierre de noviembre)', 'Salió el 1 dic · 306 de alcance · en Facebook, 339 vistas, la mejor del mes ahí', 'Publicado', 'ide-chip-go'),
 calrow('vie', '5 dic', 'Reel', 'R1 · «Nivel de paz» con la H7 y la H9', 'No se publicó en el feed: el reel de Nico se adelantó al 9 dic y tomó su lugar como reel de la H9', 'No salió', 'ide-chip-off'),
 calrow('mar', '9 dic', 'Video corto', 'C1 · Cafetera vieja vs. HiHeat', 'Salió el 16 dic como reel · 2.337 vistas, 1.545 de alcance · también en anuncios', 'Publicado', 'ide-chip-go'),
 calrow('vie', '12 dic', 'Reel', 'R2 · La H9 con Nico: el café de Ecuador', 'Salió el 9 dic · 1.988 de alcance y 121 interacciones, la pieza del mes', 'Publicado (antes)', 'ide-chip-go'),
 calrow('mar', '16 dic', 'Carrusel', 'C2 · Carrusel de videos del horno de pizza', 'Salió el 12 dic · 9,35% de engagement · en Facebook no salió (error de Meta)', 'Publicado (antes)', 'ide-chip-go'),
 calrow('vie', '19 dic', 'Reel', 'R3 · El horno de pizza, sin palabras', 'No se publicó: el horno ya tuvo su pieza en el carrusel del 12', 'No salió', 'ide-chip-off'),
 calrow('lun', '22 dic', 'Carrusel', 'C3 · Espacio libre → Navidad: Santa y la H9', 'Salió el 24 dic · portada con Santa y el video de la H9 con Jovi', 'Publicado', 'ide-chip-go'),
 calrow('—', 'diciembre', 'Historia', 'Historias (6 planeadas)', 'Se registró una: el saludo de Navidad del 24 dic', '1 de 6', 'ide-chip-hold'),
])
EXTRA = [
 ('Reel «Best Season is here» · iGlace × HiHeat', 'Colaboración', 'Publicado el 10 dic en la cuenta de iGlace, con las dos marcas juntas, y en pauta del 11 al 15 dic.'),
 ('Anuncio de Jovi en Navidad · iGlace × HiHeat', 'Solo pauta', 'El video de Jovi con el horno, la H9 y la IG18 corrió como anuncio desde el 15 dic, sin publicarse en el feed. 39 conversaciones.'),
 ('Video recap 2026 · iGlace × HiHeat', 'En producción', 'Guion listo para grabar con la voz de Daniel: el año de las dos marcas, juntas y por separado, con agradecimiento a clientes y aliados. Para publicar en colaboración al cierre del año.'),
]
extra = ''.join(f'<div class="rec-card"><div class="ide-card-top"><span class="ide-card-title">{t}</span><span class="ide-chip ide-chip-go">{c}</span></div><div class="ide-block"><p>{b}</p></div></div>' for t, c, b in EXTRA)

plan = f'''
<section class="section-block" id="ideacion">
  <div class="section-eyebrow">Plan · Diciembre</div>
  <div class="section-title">Lo planeado y lo publicado</div>
  <div class="section-sub">Cómo se cumplió el calendario de diciembre que se propuso en el informe de noviembre.</div>
  <div class="kpi-grid kpi-grid-5" style="margin-bottom:26px;">
    <div class="kpi-card primary"><div class="kpi-label">Planeadas</div><div class="kpi-value">6</div><div class="kpi-qual">3 reels, 1 video corto, 2 carruseles</div></div>
    <div class="kpi-card primary"><div class="kpi-label">Publicadas</div><div class="kpi-value">4</div><div class="kpi-qual">2 salieron antes de su fecha</div></div>
    <div class="kpi-card primary"><div class="kpi-label">No salieron</div><div class="kpi-value">2</div><div class="kpi-qual">«Nivel de paz» H7/H9 y el horno</div></div>
    <div class="kpi-card primary"><div class="kpi-label">Historias</div><div class="kpi-value">1 de 6</div><div class="kpi-qual">saludo de Navidad</div></div>
    <div class="kpi-card primary"><div class="kpi-label">Con las dos marcas</div><div class="kpi-value">3</div><div class="kpi-qual">reel, anuncio y recap</div></div>
  </div>
  <input type="radio" name="tg-ide" id="ri-0" class="tabs-radio" checked>
  <input type="radio" name="tg-ide" id="ri-1" class="tabs-radio">
  <div class="ctab-bar">
    <label class="tab-btn" for="ri-0">Calendario de diciembre</label>
    <label class="tab-btn" for="ri-1">Fuera del calendario</label>
  </div>
  <div class="comp-panel" id="panel-ide-cal">
    <div class="ide-change"><strong>Cómo quedó el mes:</strong> la H9 fue la protagonista, como se pidió: salió primero el reel de Nico (9 dic), después la cafetera vieja contra la H9 (16 dic) y cerró el mes con Santa y la H9 en Navidad (24 dic). El horno de pizza tuvo su carrusel de videos el 12 de diciembre. Quedaron sin publicar «Nivel de paz» con la H7 y la H9 y el reel del horno sin palabras, y de las historias solo salió el saludo de Navidad.</div>
    <div class="ide-cal">{cal}</div>
  </div>
  <div class="comp-panel" id="panel-ide-piezas">
    <div class="ide-panel-intro">Piezas del mes que no estaban en el calendario del feed de HiHeat.</div>
    {extra}
  </div>
  <div class="subsection-label" style="margin-top:24px;">Lectura del plan</div>
  <div class="insights-box insights-box-ide"><ul>
    <li><strong>Lo que salió funcionó mejor que noviembre:</strong> con el mismo número de piezas, el alcance casi se duplicó y la cuenta sumó 180 seguidores.</li>
    <li><strong>El contenido y la pauta fueron juntos:</strong> el reel de Nico y el de la cafetera vieja entraron a los anuncios de la H9 a los pocos días de publicarse.</li>
    <li><strong>Lo pendiente para enero:</strong> «Nivel de paz» con la H7 y la H9 y el reel del horno sin palabras ya están grabados; pueden abrir el calendario de enero sin producir de nuevo.</li>
  </ul></div>
</section>
'''

creditos = '''
<section class="section-block" id="creditos" style="border:none;padding-top:8px;">
  <div style="font-size:12.5px;color:var(--muted);line-height:1.7;">
    Datos de Metricool (Instagram y Facebook) y del administrador de anuncios de Meta, consultados el 30 de diciembre de 2026 · periodo del 1 al 30 de diciembre de 2026.<br>
    Elaborado por <a href="https://instagram.com/pro_motion.ec" target="_blank" rel="noopener" style="color:var(--accent-dark);">Pro Motion Sport Marketing · @pro_motion.ec</a> · Diciembre 2026
  </div>
</section>
'''

head = OCT[:OCT.index('<header class="report-header">')]
head = head.replace('Ideación noviembre', 'Plan de diciembre')
head = head.replace('<a class="nav-item" href="#recos">', '<a class="nav-item" href="#ventas">Ventas y retorno</a>\n<a class="nav-item" href="#recos">', 1)
header = '''<header class="report-header">
  <div class="report-brand">Marca: HiHeat</div>
  <h1 class="report-title">Informe de redes sociales · Diciembre</h1>
  <div class="report-sub">Instagram · Facebook — 1 – 30 Dic 2026 · generado el 30 Dic 2026</div>
</header>
'''
tail = OCT[OCT.index('</div></div>\n\n<script>'):]
out = head + header + resumen + posts_sec + aud + ads + ventas + recos + plan + creditos + '\n\n' + tail
out = re.sub(r'<title>.*?</title>', '<title>HiHeat — Informe de diciembre 2026</title>', out, count=1)
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out))
