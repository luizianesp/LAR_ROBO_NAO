# -*- coding: utf-8 -*-
"""
Código para robô NAO usando ALDialog - Python 2.7
Autor: Assistant
Descrição: Sistema de diálogo interativo usando o módulo ALDialog do NAO
NOTA: Reconhecimento de voz em INGLÊS (português não é suportado nativamente)
"""

import qi
import time
import sys

class NAODialogSystem:
    def __init__(self, ip="172.16.60.66", port=9559):
        """
        Inicializa o sistema de diálogo do NAO
        
        Args:
            ip (str): Endereço IP do robô NAO
            port (int): Porta de conexão
        """
        try:
            # Conecta ao robô
            self.session = qi.Session()
            self.session.connect("tcp://" + ip + ":" + str(port))
            
            # Obtém os serviços necessários
            self.dialog_service = self.session.service("ALDialog")
            self.tts = self.session.service("ALTextToSpeech")
            self.asr = self.session.service("ALSpeechRecognition")
            self.memory = self.session.service("ALMemory")
            self.motion = self.session.service("ALMotion")
            self.posture = self.session.service("ALRobotPosture")
            
            print("Conexão estabelecida com sucesso!")
            
            # IMPORTANTE: NAO não suporta português no reconhecimento de voz
            # Precisa parar o ASR antes de configurar idiomas
            try:
                # Para o ASR se estiver rodando
                try:
                    self.asr.unsubscribe("speech_recognition")
                except:
                    pass  # Se não estava subscrito, ignora
                
                # Para o motor de reconhecimento
                try:
                    self.asr.pause(True)
                except:
                    pass
                
                # Aguarda um pouco
                time.sleep(0.5)
                
                # Configura reconhecimento em inglês (mais estável)
                self.asr.setLanguage("English")
                
                # Reativa o ASR
                self.asr.pause(False)
                
                # TTS pode falar português (mas com sotaque)
                self.tts.setLanguage("Portuguese")
                print("Idioma configurado: Reconhecimento=Inglês, Fala=Português")
                
            except Exception as lang_error:
                print("Aviso - configuração de idioma:", str(lang_error))
                # Fallback para inglês em ambos se falhar
                try:
                    self.tts.setLanguage("English") 
                    print("Usando inglês para reconhecimento e fala")
                except:
                    print("Usando configuração padrão do sistema")
            
        except Exception as e:
            print("Erro ao conectar com o robô NAO:", str(e))
            sys.exit(1)
    
    def create_topic_english(self):
        """
        Cria um tópico de diálogo em INGLÊS (para reconhecimento de voz)
        Mas o robô responde em português via TTS
        """
        # Tópico em inglês para reconhecimento, respostas em português
        topic_content = """
        topic: ~conversation()
        language: enu
        
        # Greetings - comandos em inglês, respostas em português
        u:(hello hi good\ morning good\ afternoon) 
            ^call(say_portuguese "Olá! Como você está hoje?")
        
        u:(how are you)
            ^call(say_portuguese "Estou muito bem, obrigado! E você?")
        
        # Name and introduction
        u:(what is your name)
            ^call(say_portuguese "Meu nome é NAO. Sou um robô humanoide!")
        
        u:(who are you)
            ^call(say_portuguese "Eu sou o NAO, um robô inteligente!")
        
        # Capabilities
        u:(what can you do)
            ^call(say_portuguese "Posso conversar, dançar, caminhar e muito mais!")
        
        # Movement commands
        u:(dance)
            ^call(dance_and_speak)
        
        u:(stand up sit down)
            ^call(change_posture_speak)
        
        u:(walk forward move)
            ^call(walk_and_speak)
        
        u:(raise arms move arms)
            ^call(move_arms_speak)
        
        # Goodbyes
        u:(goodbye bye see you later)
            ^call(say_portuguese "Foi um prazer! Até logo!")
        
        # Default response
        u:(*)
            ^call(say_portuguese "Desculpe, não entendi. Tente falar em inglês: hello, dance, walk...")
        """
        
        # Cria o tópico
        topic_name = self.dialog_service.loadTopicContent(topic_content)
        
        # Ativa o tópico
        self.dialog_service.activateTopic(topic_name)
        self.dialog_service.subscribe("conversation")
        
        print("Tópico de diálogo criado e ativado!")
        return topic_name
    
    def create_topic_portuguese_manual(self):
        """
        Versão alternativa: Tópico em português (pode não funcionar perfeitamente)
        Use apenas se seu NAO tiver suporte customizado ao português
        """
        topic_content = u"""
        topic: ~conversa()
        language: ptb
        
        # Saudações
        u:(olá oi bom\ dia boa\ tarde) 
            Olá! Como você está hoje?
        
        u:(como você está)
            Estou muito bem, obrigado por perguntar!
        
        u:(qual seu nome)
            Meu nome é NAO. Sou um robô humanoide!
        
        u:(dance dança)
            ^call(dance_and_speak)
        
        u:(levante sente)
            ^call(change_posture_speak)
        
        u:(ande caminhe)
            ^call(walk_and_speak)
        
        u:(tchau adeus)
            Foi um prazer conversar! Até logo!
        
        u:(*)
            Desculpe, não entendi muito bem.
        """.encode('utf-8')
        
        topic_name = self.dialog_service.loadTopicContent(topic_content)
        self.dialog_service.activateTopic(topic_name)
        self.dialog_service.subscribe("conversa")
        
        return topic_name
    
    def say_portuguese(self, text):
        """
        Função para falar em português
        """
        try:
            self.tts.say(text.encode('utf-8'))
        except Exception as e:
            print("Erro ao falar:", str(e))
            # Fallback em inglês
            self.tts.say("Sorry, speech error")
    
    def dance_and_speak(self):
        """
        Dança e fala em português
        """
        try:
            self.say_portuguese("Vou dançar para você!")
            
            # Postura inicial
            self.posture.goToPosture("Stand", 0.5)
            
            # Sequência de dança
            names = ["HeadYaw", "HeadPitch", "LShoulderPitch", "RShoulderPitch", 
                     "LElbowYaw", "RElbowYaw", "LWristYaw", "RWristYaw"]
            
            # Movimento 1
            angles1 = [0.5, 0.0, -1.0, -1.0, -1.5, 1.5, 1.0, -1.0]
            times1 = [1.0] * len(names)
            
            # Movimento 2  
            angles2 = [-0.5, 0.2, -0.5, -0.5, -0.5, 0.5, -1.0, 1.0]
            times2 = [2.0] * len(names)
            
            # Executa os movimentos
            self.motion.angleInterpolation(names, [angles1, angles2], [times1, times2])
            
            # Volta à postura normal
            self.posture.goToPosture("Stand", 0.5)
            self.say_portuguese("Gostou da minha dança?")
            
        except Exception as e:
            print("Erro ao dançar:", str(e))
    
    def change_posture_speak(self):
        """
        Muda postura e fala em português
        """
        try:
            current_posture = self.posture.getPosture()
            
            if current_posture == "Stand":
                self.posture.goToPosture("Sit", 1.0)
                self.say_portuguese("Agora estou sentado")
            elif current_posture == "Sit":
                self.posture.goToPosture("Stand", 1.0) 
                self.say_portuguese("Agora estou em pé")
            else:
                self.posture.goToPosture("Stand", 1.0)
                self.say_portuguese("Voltei à posição normal")
                
        except Exception as e:
            print("Erro ao mudar postura:", str(e))
    
    def walk_and_speak(self):
        """
        Caminha e fala em português
        """
        try:
            self.say_portuguese("Vou caminhar um pouco!")
            self.motion.walkTo(0.5, 0.0, 0.0)
            self.say_portuguese("Pronto! Caminhei para você!")
        except Exception as e:
            print("Erro ao caminhar:", str(e))
    
    def move_arms_speak(self):
        """
        Move os braços e fala em português
        """
        try:
            self.say_portuguese("Vou mexer meus braços!")
            
            names = ["LShoulderPitch", "RShoulderPitch", "LElbowYaw", "RElbowYaw"]
            angles = [-1.0, -1.0, -1.5, 1.5]
            times = [1.0] * len(names)
            
            self.motion.angleInterpolation(names, angles, times)
            
            # Volta ao normal
            self.posture.goToPosture("Stand", 1.0)
            
        except Exception as e:
            print("Erro ao mover braços:", str(e))
    
    def setup_callbacks(self):
        """
        Registra as funções de callback
        """
        self.dialog_service.registerCallback("say_portuguese", self.say_portuguese)
        self.dialog_service.registerCallback("dance_and_speak", self.dance_and_speak)
        self.dialog_service.registerCallback("change_posture_speak", self.change_posture_speak) 
        self.dialog_service.registerCallback("walk_and_speak", self.walk_and_speak)
        self.dialog_service.registerCallback("move_arms_speak", self.move_arms_speak)
    
    def start_dialog(self, use_portuguese=False):
        """
        Inicia o sistema de diálogo
        
        Args:
            use_portuguese (bool): Tenta usar português (experimental)
        """
        print("\n=== Sistema de Diálogo NAO Iniciado ===")
        
        if use_portuguese:
            print("MODO EXPERIMENTAL: Tentando português...")
            print("Se não funcionar, reinicie com use_portuguese=False")
        else:
            print("MODO RECOMENDADO: Comandos em inglês, respostas em português")
            print("Comandos: 'hello', 'dance', 'walk', 'stand up', 'what can you do'")
        
        print("(Ctrl+C para parar)")
        
        try:
            # Postura inicial
            self.posture.goToPosture("Stand", 1.0)
            
            # Escolhe o tópico baseado na configuração
            if use_portuguese:
                topic_name = self.create_topic_portuguese_manual()
                self.say_portuguese("Olá! Vamos conversar em português!")
            else:
                topic_name = self.create_topic_english()
                self.say_portuguese("Olá! Fale comigo em inglês e eu respondo em português!")
            
            # Configura callbacks
            self.setup_callbacks()
            
            # Loop principal
            while True:
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\nEncerrando sistema de diálogo...")
            self.dialog_service.unsubscribe("conversation" if not use_portuguese else "conversa")
            self.dialog_service.deactivateTopic(topic_name)
            print("Sistema encerrado!")
        
        except Exception as e:
            print("Erro no sistema de diálogo:", str(e))


def main():
    """
    Função principal
    """
    # Configurações
    NAO_IP = "172.16.60.66"  # Altere para o IP do seu NAO
    NAO_PORT = 9559
    
    print("=== NAO Dialog System - Python 2.7 ===")
    print("Conectando em %s:%d" % (NAO_IP, NAO_PORT))
    
    # Cria o sistema
    nao_dialog = NAODialogSystem(NAO_IP, NAO_PORT)
    
    # ESCOLHA O MODO:
    # False = Comandos em inglês, respostas em português (RECOMENDADO)
    # True = Tenta português completo (pode não funcionar)
    nao_dialog.start_dialog(use_portuguese=False)


if __name__ == "__main__":
    main()