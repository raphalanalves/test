"""Temporário: empresa de demonstração para capturas dos materiais (apagar depois)."""
from test_avisos_e_empresa_interna import _logado
from test_copiloto import _sql, empresa  # noqa: F401
L = "(date_trunc('day', now() AT TIME ZONE 'America/Sao_Paulo') + CAST(:q AS interval)) AT TIME ZONE 'America/Sao_Paulo'"
OUT = "<scratchpad>/mat/dump"

def _seed(app, tenant, admin_id):
    from malvora_app.extensions import db
    from malvora_app.security import set_database_context
    with app.app_context():
        set_database_context(is_platform=True)
        _sql("UPDATE portal.empresas SET nome = 'Studio Aurora' WHERE id = :t", t=tenant)
        _sql("UPDATE tenants SET nome_empresa = 'Studio Aurora' WHERE id = :t", t=tenant)
        _sql("UPDATE portal.usuarios SET nome = 'Carla Mendes' WHERE id = :u", u=admin_id)
        nomes = ["Juliana Reis", "Marcos Lima", "Patrícia Souza", "Bruno Alves", "Renata Costa", "Felipe Rocha", "Aline Martins"]
        cont = []
        for i, n in enumerate(nomes):
            cont.append(_sql("INSERT INTO contatos (tenant_id, numero, nome) VALUES (:t, :num, :n) RETURNING id",
                             t=tenant, num=f"55119900{i:05d}", n=n).scalar())
        servs = {}
        for n, d, p in (("Corte feminino", 60, 120), ("Coloração", 120, 280), ("Escova", 45, 70), ("Manicure", 50, 45)):
            servs[n] = _sql("INSERT INTO servicos (tenant_id, nome, duracao_minutos, preco) VALUES (:t, :n, :d, :p) RETURNING id",
                            t=tenant, n=n, d=d, p=p).scalar()
        conversa = [("entrada", "contato", "Oi! Tem horário amanhã à tarde para corte?", "10 hours 12 minutes"),
                    ("saida", "ia", "Oi, Juliana! Tenho amanhã às 14h e às 16h30 para Corte feminino. Qual fica melhor?", "10 hours 12 minutes 20 seconds"),
                    ("entrada", "contato", "16h30 fica ótimo", "10 hours 14 minutes"),
                    ("saida", "ia", "Prontinho! Corte feminino amanhã às 16h30. Na véspera eu te mando um lembrete por aqui. 💇‍♀️", "10 hours 14 minutes 15 seconds")]
        for dirc, autor, txt, h in conversa:
            _sql("INSERT INTO mensagens (tenant_id, contato_id, direcao, autor, conteudo, created_at) "
                 "VALUES (:t, :c, :d, :a, :x, (date_trunc('day', now() AT TIME ZONE 'America/Sao_Paulo') + CAST(:q AS interval)) AT TIME ZONE 'America/Sao_Paulo')", t=tenant, c=cont[0], d=dirc, a=autor, x=txt, q=h)
        outras = [("Vocês fazem coloração no sábado?", "Fazemos sim! No sábado tenho 9h e 11h. Quer reservar um deles?", "11 hours 2 minutes"),
                  ("Consigo remarcar para sexta?", "Consegue! Sexta às 15h está livre. Posso trocar?", "12 hours 40 minutes"),
                  ("Quanto tempo leva a escova?", "Uns 45 minutos. Quer ver os horários de amanhã?", "14 hours 5 minutes"),
                  ("Obrigada, até quinta!", "Até quinta, Renata! Te mando o lembrete na véspera.", "15 hours 18 minutes"),
                  ("Tem vaga hoje no fim da tarde?", "Hoje às 18h ainda tenho um horário. Fecho para você?", "16 hours 30 minutes"),
                  ("Perfeito, confirmado", "Confirmado! Qualquer coisa é só chamar por aqui.", "17 hours 12 minutes")]
        for i, (txt, resp, q) in enumerate(outras, 1):
            _sql(f"INSERT INTO mensagens (tenant_id, contato_id, direcao, autor, conteudo, created_at) VALUES (:t, :c, 'entrada', 'contato', :x, {L})",
                 t=tenant, c=cont[i], x=txt, q=q)
            _sql(f"INSERT INTO mensagens (tenant_id, contato_id, direcao, autor, conteudo, created_at) VALUES (:t, :c, 'saida', 'ia', :x, {L} + interval '20 seconds')",
                 t=tenant, c=cont[i], x=resp, q=q)
        agenda = [(0, "Corte feminino", "1 day 16 hours 30 minutes"), (1, "Escova", "1 day 10 hours"), (2, "Coloração", "2 days 13 hours"),
                  (3, "Manicure", "2 days 15 hours"), (4, "Corte feminino", "3 days 9 hours"), (5, "Escova", "1 day 18 hours"),
                  (6, "Manicure", "3 days 11 hours"), (1, "Coloração", "5 days 14 hours"), (2, "Escova", "6 days 10 hours"),
                  (3, "Corte feminino", "7 days 16 hours"), (4, "Manicure", "8 days 9 hours"), (5, "Corte feminino", "9 days 15 hours")]
        for c, s, quando in agenda:
            dur = {"Corte feminino": 60, "Coloração": 120, "Escova": 45, "Manicure": 50}[s]
            _sql("INSERT INTO agendamentos (tenant_id, contato_id, servico_id, inicio, fim, status, valor) VALUES "
                 "(:t, :c, :s, (date_trunc('day', now() AT TIME ZONE 'America/Sao_Paulo') + CAST(:q AS interval)) AT TIME ZONE 'America/Sao_Paulo', (date_trunc('day', now() AT TIME ZONE 'America/Sao_Paulo') + CAST(:q AS interval)) AT TIME ZONE 'America/Sao_Paulo' + make_interval(mins => :d), 'agendado', 0)",
                 t=tenant, c=cont[c], s=servs[s], q=quando, d=dur)

        # módulos do Instagram e Desempenho
        for m in ("instagram", "instagram_respostas", "publicador", "inteligencia"):
            _sql("INSERT INTO tenant_modulos (tenant_id, modulo_codigo, ativo) VALUES (:t, :m, true) "
                 "ON CONFLICT (tenant_id, modulo_codigo) DO UPDATE SET ativo = true", t=tenant, m=m)
        _sql("INSERT INTO instagram_conexao (tenant_id, conta_id, usuario, status, respostas_ligadas, modo, token_expira_em) "
             "VALUES (:t, '17841400000000001', 'studioaurora', 'conectado', true, 'envio', now() + interval '50 days') "
             "ON CONFLICT (tenant_id) DO UPDATE SET status='conectado', respostas_ligadas=true, modo='envio'", t=tenant)
        regras = [("Preço e horários", ["preço", "valor", "quanto"], ["Te mandei no direct! 💜"],
                   ["Oi! Os valores e horários livres estão aqui: wa.me/5511999990000. Te ajudo a marcar?"]),
                  ("Quero agendar", ["agendar", "horário", "vaga"], ["Chamei no direct para marcar! ✨"],
                   ["Que bom! Me chama no WhatsApp que já vejo os horários: wa.me/5511999990000"]),
                  ("Onde fica", ["endereço", "onde fica", "localização"], ["Te mandei a localização no direct 📍"],
                   ["Ficamos na Rua das Flores, 120. Quer marcar um horário?"])]
        rid = []
        for i, (n, pal, pub, dm) in enumerate(regras):
            rid.append(_sql("INSERT INTO instagram_regras (tenant_id, tipo, nome, palavras, respostas_publicas, respostas_direct, ordem) "
                            "VALUES (:t, 'palavra', :n, :p, :pu, :d, :o) RETURNING id", t=tenant, n=n, p=pal, pu=pub, d=dm, o=i).scalar())
        inter = [("comentario", "mari.alves", "Qual o valor da coloração?", "regra", 0, "respondido", "Te mandei no direct! 💜", "Oi! Os valores e horários livres estão aqui: wa.me/5511999990000. Te ajudo a marcar?", 465),
                 ("comentario", "bia_fernandes", "Amei esse corte! Tem vaga essa semana?", "regra", 1, "respondido", "Chamei no direct para marcar! ✨", "Que bom! Me chama no WhatsApp que já vejo os horários: wa.me/5511999990000", 70),
                 ("direct", "carol.santos", "Vocês ficam onde?", "regra", 2, "respondido", None, "Ficamos na Rua das Flores, 120. Quer marcar um horário?", 140),
                 ("comentario", "lu.prado", "Que lindo 😍", "ia", None, "respondido", "Obrigada, Lu! 💜", None, 200),
                 ("direct", "rafa.mendes", "Fiz escova ontem e caiu no mesmo dia, queria resolver", "equipe", None, "para_equipe", None, None, 260)]
        for i, (tp, au, tx, ac, ri, st, pub, dm, m) in enumerate(inter):
            _sql("INSERT INTO instagram_interacoes (tenant_id, tipo, externo_id, autor, texto, acao, regra_id, status, resposta_publica, resposta, created_at) "
                 f"VALUES (:t, :tp, :e, :au, :tx, :ac, :ri, :st, :pub, :dm, {L})",
                 t=tenant, tp=tp, e=f"demo{i}", au=au, tx=tx, ac=ac, ri=rid[ri] if ri is not None else None, st=st, pub=pub, dm=dm, q=f"{10 + m // 60} hours {m % 60} minutes")
        pubs = [("feed", "imagem", "Antes e depois|Coloração cobre com brilho ✨", "1 day 11 hours", "agendado"),
                ("reels", "video", "Penteados de fim de ano|3 penteados rápidos para as festas", "2 days 18 hours", "agendado"),
                ("carrossel", "imagem", "Cabelo no verão|5 cuidados para o sol e a piscina", "4 days 10 hours", "aguardando_aprovacao"),
                ("story", "imagem", "Horários de sábado|Últimos horários de sábado!", "5 days 9 hours", "agendado"),
                ("feed", "imagem", "Nossa equipe|Conheça quem cuida de você", "-3 days 11 hours", "publicado"),
                ("reels", "video", "Escova em 1 minuto|Escova modelada passo a passo", "-5 days 18 hours", "publicado"),
                ("feed", "imagem", "Manicure às terças|Terça é dia de manicure", "8 days 12 hours", "agendado")]
        for fmt, mt, leg, q, st in pubs:
            _sql(f"INSERT INTO instagram_publicacoes (tenant_id, formato, midia_tipo, legenda, titulo, agendado_para, status, publicado_em) "
                 f"VALUES (:t, :f, :mt, :l, :ti, {L}, :st, CASE WHEN :st = 'publicado' THEN {L} END)",
                 t=tenant, f=fmt, mt=mt, l=leg.split('|')[1], ti=leg.split('|')[0], q=q, st=st)
        import random
        random.seed(7)
        seg = 2760
        for d in range(55, -1, -1):
            novos = random.randint(6, 22); seg += novos
            _sql("INSERT INTO instagram_perfil_dias (tenant_id, dia, seguidores, novos_seguidores, alcance, visualizacoes, visitas_perfil, interacoes, contas_engajadas, cliques_site, posts) "
                 "VALUES (:t, (now() AT TIME ZONE 'America/Sao_Paulo')::date - :d, :s, :n, :a, :v, :vp, :i, :ce, :cs, :p)",
                 t=tenant, d=d, s=seg, n=novos, a=int(random.randint(1100, 2000) * (1.25 if d < 28 else 1)), v=int(random.randint(2800, 4800) * (1.3 if d < 28 else 1)), vp=int(random.randint(70, 140) * (1.2 if d < 28 else 1)),
                 i=int(random.randint(90, 200) * (1.35 if d < 28 else 1)), ce=random.randint(50, 150), cs=random.randint(8, 30), p=1 if d % 3 == 0 else 0)
        posts = [("REELS", "Escova modelada em 1 minuto.", 4, 412, 38, 5200, 9800, 61, 44), ("IMAGE", "Conheça a nossa equipe.", 2, 236, 21, 2100, 3400, 12, 6),
                 ("CAROUSEL_ALBUM", "Antes e depois: luzes.", 7, 389, 52, 4100, 6900, 88, 23), ("REELS", "Corte bob em 30 segundos.", 11, 604, 47, 7600, 14200, 95, 71),
                 ("IMAGE", "Horários de dezembro.", 14, 158, 33, 1500, 2300, 9, 4)]
        for i, (tp, leg, dias, cu, co, al, vi, sa, co2) in enumerate(posts):
            _sql("INSERT INTO instagram_posts (tenant_id, media_id, tipo, legenda, publicado_em, curtidas, comentarios, alcance, visualizacoes, salvos, compartilhamentos, interacoes) "
                 "VALUES (:t, :m, :tp, :l, (date_trunc('day', now() AT TIME ZONE 'America/Sao_Paulo') - make_interval(days => :d) + interval '18 hours') AT TIME ZONE 'America/Sao_Paulo', :cu, :co, :al, :vi, :sa, :c2, :it)",
                 t=tenant, m=f"1790000000000{i}", tp=tp, l=leg, d=dias, cu=cu, co=co, al=al, vi=vi, sa=sa, c2=co2, it=cu + co + sa + co2)
        # histórico de 4 semanas para o Desempenho do WhatsApp (contatos fictícios)
        prim = ["Ana", "Beatriz", "Camila", "Daniela", "Eduarda", "Fernanda", "Gabriela", "Helena", "Isabela", "Larissa",
                "Mariana", "Natália", "Olívia", "Paula", "Rafaela", "Sabrina", "Tatiane", "Vanessa", "Bianca", "Clara",
                "Diego", "Lucas", "Pedro", "Rodrigo", "Thiago", "Vitor", "Carolina", "Letícia", "Priscila", "Simone"]
        sob = ["Andrade", "Barros", "Campos", "Duarte", "Freitas", "Gomes", "Moraes", "Nunes", "Pires", "Ribeiro"]
        random.seed(11)
        lst = list(servs)
        for i in range(58):
            c = _sql("INSERT INTO contatos (tenant_id, numero, nome) VALUES (:t, :num, :n) RETURNING id",
                     t=tenant, num=f"55119800{i:05d}", n=f"{prim[i % 30]} {sob[(i * 7) % 10]}").scalar()
            dia = random.randint(2, 27)
            hora = random.randint(9, 19)
            nmsg = random.choice([2, 3, 4, 6, 8, 10])
            for k in range(nmsg):
                _sql(f"INSERT INTO mensagens (tenant_id, contato_id, direcao, autor, conteudo, created_at) VALUES (:t, :c, :d, :a, 'Mensagem de exemplo', {L})",
                     t=tenant, c=c, d="entrada" if k % 2 == 0 else "saida", a="contato" if k % 2 == 0 else "ia",
                     q=f"-{dia} days {hora} hours {k * 2} minutes")
            r = random.random()
            if r < 0.62:   # pediu horário
                sv = lst[i % 4]
                st = "concluido" if r < 0.42 else "nao_compareceu"
                q = f"-{max(dia - random.randint(1, 3), 1)} days {random.randint(9, 18)} hours"
                _sql(f"INSERT INTO agendamentos (tenant_id, contato_id, servico_id, inicio, fim, status, valor, created_at) VALUES "
                     f"(:t, :c, :s, {L}, {L} + interval '1 hour', :st, :v, now() - make_interval(days => :dd))",
                     t=tenant, c=c, s=servs[sv], q=q, st=st, dd=dia,
                     v={"Corte feminino": 120, "Coloração": 280, "Escova": 70, "Manicure": 45}[sv])
                if st == "concluido" and i % 4 == 0:   # às vezes a equipe entra
                    _sql(f"INSERT INTO mensagens (tenant_id, contato_id, direcao, autor, conteudo, created_at) VALUES (:t, :c, 'saida', 'humano', 'Mensagem de exemplo', {L})",
                         t=tenant, c=c, q=f"-{dia} days {hora} hours 30 minutes")
        db.session.commit()
        return cont

def test_dump(app, tenant, empresa):  # noqa: F811
    cont = _seed(app, tenant, empresa["admin"])
    cli = _logado(app, empresa["admin"])
    for nome, url in (("conversas", "/conversas"), ("conversa", f"/conversas/{cont[0]}"), ("agenda", "/agenda"),
                      ("clientes", "/clientes"), ("painel", "/painel"), ("desempenho", "/desempenho"), ("ig-respostas", "/marketing/respostas"), ("ig-calendario", "/marketing/calendario"), ("ig-desempenho", "/marketing/desempenho"), ("funil", "/desempenho?aba=funil"), ("dagenda", "/desempenho?aba=agenda")):
        r = cli.get(url, follow_redirects=True)
        open(f"{OUT}/{nome}.html", "w").write(r.get_data(as_text=True))
        print(nome, r.status_code, len(r.data))
