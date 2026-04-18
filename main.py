
import os
import pyttsx3  
import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
from google import genai

# ==========================================================
# 1. CONFIGURAÇÕES E CHAVE DE API
# ==========================================================
# SUBSTITUA O TEXTO ABAIXO PELA SUA CHAVE ANTES DE TESTAR LOCALMENTE
# AO SUBIR PARA O GITHUB, MANTENHA O TEXTO "SUA_CHAVE_AQUI" POR SEGURANÇA
MINHA_API_KEY = "SUA_CHAVE_AQUI"

MODELO_ESTAVEL = 'gemini-flash-latest'
client = genai.Client(api_key=MINHA_API_KEY)

def falar(texto):
    """
    Transforma texto em voz nativa com velocidade acelerada (1.5x).
    """
    print(f"Assistente: {texto}")
    try:
        engine = pyttsx3.init()
        
        # Ajuste de velocidade: 300 é aproximadamente 1.5x a velocidade normal
        engine.setProperty('rate', 300) 
        
        # Limpeza de caracteres de formatação Markdown para uma fala limpa
        texto_limpo = texto.replace("*", "").replace("#", "")
        
        engine.say(texto_limpo)
        engine.runAndWait()
        
    except Exception as e:
        print(f"Erro na saída de áudio: {e}")

def ouvir_usuario():
    """
    Captura áudio do microfone local e converte em texto.
    """
    fs = 44100  # Frequência de amostragem
    segundos = 5
    print("\n--- 🎙️  Estou ouvindo (fale por 5 segundos)... ---")
    
    # Gravação via SoundDevice (Evita bugs de driver PyAudio no Windows)
    gravacao = sd.rec(int(segundos * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()
    write('pergunta.wav', fs, gravacao)
    
    # Reconhecimento de fala
    rec = sr.Recognizer()
    with sr.AudioFile('pergunta.wav') as source:
        audio = rec.record(source)
        try:
            texto = rec.recognize_google(audio, language="pt-BR")
            print(f"Você disse: {texto}")
            return texto
        except:
            return None

# ==========================================================
# 2. FLUXO DE EXECUÇÃO (LOOP PRINCIPAL)
# ==========================================================
print("--- ASSISTENTE DE VOZ INTEGRADO (VERSÃO GOOGLE) ---")
falar("Olá! O sistema está pronto. Como posso te ajudar hoje?")

while True:
    pergunta = ouvir_usuario()
    
    if pergunta:
        # Comandos de encerramento
        if pergunta.lower() in ['sair', 'parar', 'tchau', 'encerrar', 'finalizar']:
            falar("Entendido. Encerrando o assistente. Até logo!")
            break
            
        try:
            # Envio da pergunta para a Inteligência Artificial
            response = client.models.generate_content(
                model=MODELO_ESTAVEL, 
                contents=pergunta
            )
            
            if response.text:
                falar(response.text)
                
        except Exception as e:
            print(f"Erro na comunicação com a IA: {e}")
            falar("Desculpe, tive um problema ao processar sua pergunta.")
    else:
        print("Silêncio detectado. Aguardando novo comando...")



