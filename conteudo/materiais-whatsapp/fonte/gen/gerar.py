import re, sys, pathlib
SRC = pathlib.Path(sys.argv[1])
def svg(nome, cls="logo"):
    t = (SRC / "logos" / f"{nome}.svg").read_text()
    t = re.sub(r"<title>.*?</title>", "", t)
    t = t.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" fill="currentColor" ', 1)
    t = t.replace('fill="white"', 'fill="currentColor"')
    return t
MS = '<svg class="logo" viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><rect x="1" y="1" width="10.4" height="10.4"/><rect x="12.6" y="1" width="10.4" height="10.4"/><rect x="1" y="12.6" width="10.4" height="10.4"/><rect x="12.6" y="12.6" width="10.4" height="10.4"/></svg>'
ASAAS = (SRC / "logos" / "asaas.svg").read_text().replace('<svg ', '<svg class="logo marca-palavra" aria-hidden="true" ', 1).replace('fill="white"', 'fill="currentColor"')
INTEG = f'''<footer class="integra">
  <p class="integra-tit">Integrado com</p>
  <ul>
    <li>{svg("meta")}<span>Meta</span></li>
    <li>{svg("whatsapp")}<span>WhatsApp</span></li>
    <li>{svg("instagram")}<span>Instagram</span></li>
    <li>{svg("mercadopago")}<span>Mercado Pago</span></li>
    <li class="so-marca" aria-label="Asaas">{ASAAS}</li>
    <li>{MS}<span>Microsoft</span></li>
    <li>{svg("google")}<span>Google</span></li>
    <li class="so-marca" aria-label="AppBarber"><img class="logo-img" src="logos/appbarber-branco.png" alt=""></li>
  </ul>
</footer>'''
TOPO = '''<header class="topo"><div class="marca"><img src="simbolo-principal.png" alt=""><span>MALVORA</span></div>{direita}</header>'''
def pagina(titulo, classe, corpo):
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{titulo}</title>
<link rel="stylesheet" href="base.css"></head><body><main class="peca {classe}"><div class="grao"></div>{corpo}</main></body></html>'''

wa_tag = f'<p class="produto">{svg("whatsapp", "ico")}WhatsApp com IA</p>'
whatsapp = pagina("WhatsApp · Malvora", "p-whatsapp", TOPO.format(direita=wa_tag) + '''
<h1>Seu WhatsApp<br>atende sozinho.</h1>
<section class="linha">
  <ul class="pontos">
    <li><strong>Responde na hora</strong><span>De dia, de noite e no fim de semana.</span></li>
    <li><strong>Agenda e lembra</strong><span>Marca o horário e avisa na véspera.</span></li>
    <li><strong>Chama a sua equipe</strong><span>Quando o assunto pede uma pessoa.</span></li>
  </ul>
  <figure class="tela"><div class="tela-moldura"><img src="bolhas.png" alt="Conversa real do portal: a IA marca um corte para amanhã às 16h30"></div>
    <figcaption>Tela real do portal, com dados ilustrativos</figcaption></figure>
</section>''' + INTEG)

capa = pagina("Malvora", "p-capa", TOPO.format(direita='<p class="site"><a href="https://malvora.com.br">malvora.com.br</a></p>') + f'''
<h1 class="h-capa">Atende, agenda<br>e responde<br>por você.</h1>
<p class="sub">No WhatsApp e no Instagram da sua empresa, com IA e um time especializado por trás.</p>
<ul class="produtos">
  <li class="c-wa">{svg("whatsapp","ico")}<span><strong>WhatsApp</strong>atendimento e agenda</span></li>
  <li class="c-ig">{svg("instagram","ico")}<span><strong>Instagram</strong>comentários, direct e calendário</span></li>
  <li class="c-time"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="8" cy="8.5" r="3.2"/><circle cx="16.5" cy="9.5" r="2.6"/><path d="M2.8 19.5c.6-3.2 2.7-5 5.2-5s4.6 1.8 5.2 5"/><path d="M13.6 15.2c.9-.8 1.9-1.2 2.9-1.2 2.1 0 3.8 1.5 4.3 4.3"/></svg><span><strong>Time especializado</strong>gente de verdade acompanhando</span></li>
</ul>''' + INTEG)
(SRC / "whatsapp.html").write_text(whatsapp)
(SRC / "capa.html").write_text(capa)

# ---------------------------------------------------------------- peças 3 a 10
def ic(path):
    return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
I_TIME = ic('<circle cx="8" cy="8.5" r="3.2"/><circle cx="16.5" cy="9.5" r="2.6"/><path d="M2.8 19.5c.6-3.2 2.7-5 5.2-5s4.6 1.8 5.2 5"/><path d="M13.6 15.2c.9-.8 1.9-1.2 2.9-1.2 2.1 0 3.8 1.5 4.3 4.3"/>')
I_AJUSTE = ic('<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
I_GRAF = ic('<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>')
I_RELOGIO = ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>')
I_CONVERSA = ic('<path d="M5 18.5V6.5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H9z"/><path d="M9 9.5h6M9 12.5h4"/>')
CAP = '<p class="cap-dados rodape-tela">Telas reais do portal, com dados ilustrativos</p>'
def tag(txt, cls="", nome="whatsapp"):
    return f'<p class="produto {cls}">{svg(nome, "ico")}{txt}</p>'
def painel(img, rot, alt):
    return f'<figure><span class="rotulo-tela">{rot}</span><div class="painel"><img src="{img}.png" alt="{alt}"></div></figure>'

wa_portal = pagina("WhatsApp no portal · Malvora", "p-wa-portal", TOPO.format(direita=tag("WhatsApp no portal")) + f'''
<h1 class="h-m">Tudo num<br>só lugar.</h1>
<p class="sub-m">Conversas, agenda e clientes no portal, no computador ou no celular.</p>
<section class="telas-wa">
  {painel("t-conversas", "Conversas", "Lista de conversas atendidas pela IA")}
  <div class="dir">
    {painel("t-agenda", "Agenda", "Calendário do mês com os horários marcados")}
    {painel("t-clientes", "Clientes", "Clientes com horário marcado")}
  </div>
</section>{CAP}''' + INTEG)

resultados = pagina("Resultados · Malvora", "p-resultados", TOPO.format(direita=tag("Resultados")) + f'''
<h1 class="h-m">Veja quem virou<br>cliente.</h1>
<p class="sub-m">Quantos conversaram, se interessaram e foram atendidos.</p>
<section class="telas-pilha">
  <figure><div class="painel"><img src="t-funil.png" alt="Funil: conversaram, qualificados e atendimento realizado"></div></figure>
  {painel("t-funil-kpis", "Indicadores", "Conversão, qualificados, conversões só com a IA e tempo até converter")}
</section>
<p class="cap-dados rodape-tela">Tela real do portal, com dados ilustrativos (variam em cada empresa)</p>''' + INTEG)

instagram = pagina("Instagram · Malvora", "p-instagram", TOPO.format(direita=tag("Instagram com IA", "ig", "instagram")) + f'''
<h1>Comentário<br>vira conversa.</h1>
<ul class="cols3 ig">
  <li><strong>Responde na hora</strong><span>Comentários e direct, com as regras da sua empresa.</span></li>
  <li><strong>Leva ao WhatsApp</strong><span>Manda o link certo para marcar o horário.</span></li>
  <li><strong>Chama a equipe</strong><span>Reclamação e reembolso vão para uma pessoa.</span></li>
</ul>
<section class="telas-pilha">
  {painel("t-ig-resp2", "Respostas do Instagram", "Comentário respondido pela IA e direct passado para a equipe")}
</section>
<p class="cap-dados rodape-tela">Tela real do portal, com dados ilustrativos</p>''' + INTEG)

ig_portal = pagina("Instagram no portal · Malvora", "p-ig-portal", TOPO.format(direita=tag("Instagram no portal", "ig", "instagram")) + f'''
<h1 class="h-m">Planeje, publique<br>e acompanhe.</h1>
<section class="telas-pilha">
  {painel("t-ig-cal", "Calendário", "Publicações agendadas, uma aguardando aprovação")}
  {painel("t-ig-des", "Desempenho", "Seguidores, alcance, visualizações, visitas ao perfil e interações")}
  {painel("t-ig-resp-kpis", "Respostas da semana", "Mensagens recebidas, respondidas e passadas para a equipe")}
</section>{CAP}''' + INTEG)

def cor(i, n=6):
    a, b = (157, 143, 245), (0, 212, 170)
    t = i / (n - 1)
    return "#%02X%02X%02X" % tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))
passos_j = [("Instagram", "Alguém comenta no seu post."), ("Direct", "A IA responde e manda o link do WhatsApp."),
            ("WhatsApp", "Tira as dúvidas e mostra os horários."), ("Agenda", "O horário fica marcado no portal."),
            ("Lembrete", "Na véspera, o cliente recebe o aviso."), ("Volta", "Depois, a Malvora chama de novo.")]
jornada = "".join(f'<li><span class="n" style="background:{cor(i)}">{i+1}</span><strong>{t}</strong><span>{d}</span></li>' for i, (t, d) in enumerate(passos_j))
juntos = pagina("WhatsApp e Instagram · Malvora", "p-juntos", TOPO.format(direita=f'<p class="produto duo">{svg("instagram", "ico")}<span class="c-roxo">Instagram</span>&nbsp;+&nbsp;<span class="c-verde">WhatsApp</span></p>') + f'''
<h1 class="h-m">Do comentário<br>à agenda.</h1>
<p class="sub-m">O link com código mostra de qual post veio cada cliente.</p>
<ol class="jornada">{jornada}</ol>''' + INTEG)

time_ = pagina("Time especializado · Malvora", "p-time", TOPO.format(direita=f'<p class="produto neutro">{I_TIME}Time especializado</p>') + f'''
<h1 class="h-m">Gente de verdade<br>junto com a IA.</h1>
<p class="sub-m">Por trás da IA, um time que conhece o seu negócio e acompanha os resultados.</p>
<ul class="grade2">
  <li>{I_AJUSTE}<strong>Configura com você</strong><span>A IA aprende o jeito da sua empresa.</span></li>
  <li>{I_GRAF}<strong>Acompanha os números</strong><span>E sugere ajustes no atendimento.</span></li>
  <li>{I_RELOGIO}<strong>Responde rápido</strong><span>Especialista em até 24 h úteis.</span></li>
  <li>{I_CONVERSA}<strong>Consultorias</strong><span>Para tirar o melhor do portal.</span></li>
</ul>''' + INTEG)

esp = [("Atendimento com IA no WhatsApp", "var(--agua)"), ("Agenda e lembretes", "var(--agua)"), ("Cobrança na conversa", "var(--agua)"),
       ("Respostas no Instagram", "#9D8FF5"), ("Calendário de publicações", "#9D8FF5"), ("Desempenho e relatórios", "#C9CCE0")]
malvora = pagina("O que a Malvora faz", "p-malvora", TOPO.format(direita='<p class="site"><a href="https://malvora.com.br">malvora.com.br</a></p>') + '''
<h1 class="h-m">O que a<br>Malvora faz?</h1>
<p class="sub-m">Atende os clientes da sua empresa no WhatsApp e no Instagram com IA, organiza tudo num portal e tem um time especializado acompanhando.</p>
<ul class="esp">''' + "".join(f'<li><span class="ponto" style="background:{c}"></span>{t}</li>' for t, c in esp) + '''</ul>''' + INTEG)

comecar = pagina("Como começar · Malvora", "p-comecar", TOPO.format(direita='<p class="site"><a href="https://malvora.com.br">malvora.com.br</a></p>') + '''
<h1 class="h-m">Como<br>começar?</h1>
<ol class="passos">
  <li><span class="n" style="color:#9D8FF5">1</span><div><strong>Teste grátis</strong><span>Conecte o WhatsApp e veja a IA atendendo, sem cartão.</span></div></li>
  <li><span class="n" style="color:#4FB1CF">2</span><div><strong>Configuração com o time</strong><span>A gente ajusta a IA ao jeito da sua empresa.</span></div></li>
  <li><span class="n" style="color:var(--agua)">3</span><div><strong>Consultorias</strong><span>Para tirar dúvidas e melhorar os resultados.</span></div></li>
</ol>
<div class="contato"><div><p>Site</p><a href="https://malvora.com.br"><strong>malvora.com.br</strong></a></div><div class="dir"><p>Instagram</p><a href="https://www.instagram.com/malvora_hub/"><strong>@malvora_hub</strong></a></div></div>''' + INTEG)

for nome, html in (("wa-portal", wa_portal), ("resultados", resultados), ("instagram", instagram), ("ig-portal", ig_portal),
                   ("juntos", juntos), ("time", time_), ("malvora", malvora), ("comecar", comecar)):
    (SRC / f"{nome}.html").write_text(html)
