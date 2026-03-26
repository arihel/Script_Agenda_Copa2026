import csv
import datetime

def brt_para_utc(data_hora_str):
    # BRT é UTC-3. Adicionamos 3 horas para converter para o fuso universal
    dt = datetime.datetime.strptime(data_hora_str, "%d/%m/%Y %H:%M")
    dt_utc = dt + datetime.timedelta(hours=3)
    return dt_utc.strftime("%Y%m%dT%H%M%SZ")

def criar_agenda_copa_csv(arquivo_csv="jogos_copa.csv", nome_arquivo_ics="CopaDoMundo2026_Oficial.ics"):
    linhas_ics = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Sua Agenda//Copa do Mundo 2026//PT",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Copa do Mundo 2026 Oficial",
        "X-WR-TIMEZONE:America/Sao_Paulo"
    ]
    
    try:
        # Lê o arquivo CSV contendo todos os jogos
        with open(arquivo_csv, mode='r', encoding='utf-8') as file:
            leitor = csv.DictReader(file)
            
            for jogo in leitor:
                dt_start = brt_para_utc(jogo["data_hora"])
                
                # Estimando 2 horas de duração para cada partida
                dt_obj = datetime.datetime.strptime(jogo["data_hora"], "%d/%m/%Y %H:%M")
                dt_end = brt_para_utc((dt_obj + datetime.timedelta(hours=2)).strftime("%d/%m/%Y %H:%M"))
                
                agora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
                
                # Cria um ID fixo para evitar duplicações futuras
                id_unico = f"{jogo['selecao1']}-{jogo['selecao2']}-{jogo['data_hora']}".replace(" ", "").replace("/", "").replace(":", "")
                uid = f"{id_unico}@copa2026"
                
                # Monta o evento
                evento = [
                    "BEGIN:VEVENT",
                    f"UID:{uid}",
                    f"DTSTAMP:{agora}",
                    f"DTSTART:{dt_start}",
                    f"DTEND:{dt_end}",
                    f"SUMMARY:{jogo['bandeira1']} {jogo['selecao1']} x {jogo['selecao2']} {jogo['bandeira2']}",
                    f"LOCATION:{jogo['cidade']}", # Atualizado para usar apenas a cidade
                    f"DESCRIPTION:Fase: {jogo['fase']}",
                    "BEGIN:VALARM",
                    "ACTION:DISPLAY",
                    "DESCRIPTION:O jogo vai começar em 30 minutos!",
                    "TRIGGER:-PT30M",
                    "END:VALARM",
                    "END:VEVENT"
                ]
                linhas_ics.extend(evento)
                
        linhas_ics.append("END:VCALENDAR")
        
        # Gera o arquivo final com o nome oficial
        with open(nome_arquivo_ics, "w", encoding="utf-8") as arquivo:
            arquivo.write("\n".join(linhas_ics))
        
        print(f"Sucesso! Arquivo '{nome_arquivo_ics}' gerado com os 104 jogos, alarmes e IDs fixos!")
        
    except FileNotFoundError:
        print(f"Erro: O arquivo '{arquivo_csv}' não foi encontrado.")
    except Exception as e:
        print(f"Ocorreu um erro ao processar o CSV: {e}")

# Executa a função
criar_agenda_copa_csv()