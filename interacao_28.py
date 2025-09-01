#!/usr/bin/env python
# coding: utf-8

# NAO QR CODE INTERATIVO - MÚLTIPLAS AÇÕES COM CABEÇA FIXA

from naoqi import ALProxy
import time

class NAOInteractiveQR:
    def __init__(self):
        """Inicializa todos os serviços"""
        try:
            self.barcode = ALProxy("ALBarcodeReader", "127.0.0.1", 9559)
            self.memory = ALProxy("ALMemory", "127.0.0.1", 9559)
            self.tts = ALProxy("ALTextToSpeech", "127.0.0.1", 9559)
            self.leds = ALProxy("ALLeds", "127.0.0.1", 9559)
            self.motion = ALProxy("ALMotion", "127.0.0.1", 9559)
            self.posture = ALProxy("ALRobotPosture", "127.0.0.1", 9559)
            
            # Serviços para controlar comportamentos automáticos
            try:
                self.autonomous_life = ALProxy("ALAutonomousLife", "127.0.0.1", 9559)
                self.background_movement = ALProxy("ALBackgroundMovement", "127.0.0.1", 9559)
                self.basic_awareness = ALProxy("ALBasicAwareness", "127.0.0.1", 9559)
                
                self.autonomous_services = True
                print("✓ Serviços autônomos detectados")
                
            except:
                self.autonomous_services = False
                print("⚠ Alguns serviços autônomos não disponíveis")
            
            # Dicionário de ações QR
            self.qr_actions = {
                "ola": self.action_hello,
                "olá": self.action_hello,
                "hello": self.action_hello,
                "sentar": self.action_sit,
                "sit": self.action_sit,
                "andar": self.action_walk,
                "walk": self.action_walk,
                "robotica": self.action_robotics,
                "robotica": self.action_robotics,
                "robotics": self.action_robotics,
                "soma": self.action_math,
                "soma": self.action_math,
                "math": self.action_math,
                "matematica": self.action_math
            }
            
            self.interaction_started = False
            self.cards_shown = 0  # Contador de cartões apresentados
            self.min_cards_required = 2  # Mínimo de cartões para finalizar
            
            print("✓ Serviços principais conectados")
            
        except Exception as e:
            print("Erro na conexão: {}".format(e))
            raise

    def disable_autonomous_behaviors(self):
        """Desabilita TODOS os comportamentos automáticos que mexem a cabeça"""
        try:
            print("Desabilitando movimentos automáticos...")
            
            if self.autonomous_services:
                try:
                    if self.autonomous_life.getState() != "disabled":
                        self.autonomous_life.setState("disabled")
                        print("✓ Vida autônoma desabilitada")
                except Exception as e:
                    print("⚠ Erro ao desabilitar vida autônoma: {}".format(e))
                
                try:
                    self.background_movement.setEnabled(False)
                    print("✓ Movimentos de fundo desabilitados")
                except Exception as e:
                    print("⚠ Erro movimentos de fundo: {}".format(e))
                
                try:
                    if self.basic_awareness.isEnabled():
                        self.basic_awareness.setEnabled(False)
                        print("✓ Basic Awareness desabilitado")
                except Exception as e:
                    print("⚠ Erro Basic Awareness: {}".format(e))
            
            try:
                self.motion.stopMove()
                print("✓ Movimentos ativos parados")
            except:
                pass
            
            # Garantir rigidez na cabeça
            self.motion.setStiffnesses("Head", 1.0)
            print("✓ Rigidez máxima aplicada à cabeça")
            
            time.sleep(0.5)
            
        except Exception as e:
            print("Erro ao desabilitar comportamentos: {}".format(e))

    def fix_head_position_for_qr(self):
        """Fixa a cabeça em posição ideal para QR e TRAVA"""
        try:
            print("Fixando posição da cabeça...")
            
            head_yaw = 0.0
            head_pitch = 0.15
            
            self.motion.setAngles("HeadYaw", head_yaw, 0.1)
            self.motion.setAngles("HeadPitch", head_pitch, 0.1)
            
            time.sleep(2)
            
            self.motion.setStiffnesses("HeadYaw", 1.0)
            self.motion.setStiffnesses("HeadPitch", 1.0)
            
            self.motion.setAngles("HeadYaw", head_yaw, 0.05)
            self.motion.setAngles("HeadPitch", head_pitch, 0.05)
            
            time.sleep(1)
            
            print("✓ Cabeça TRAVADA na posição de leitura")
            
        except Exception as e:
            print("Erro ao fixar cabeça: {}".format(e))

    def maintain_head_position(self):
        """Força a cabeça a manter a posição durante toda a leitura"""
        try:
            target_yaw = 0.0
            target_pitch = 0.15
            
            current_yaw = self.motion.getAngles("HeadYaw", True)[0]
            current_pitch = self.motion.getAngles("HeadPitch", True)[0]
            
            if abs(current_yaw - target_yaw) > 0.05:
                self.motion.setAngles("HeadYaw", target_yaw, 0.3)
            
            if abs(current_pitch - target_pitch) > 0.05:
                self.motion.setAngles("HeadPitch", target_pitch, 0.3)
            
        except Exception as e:
            print("Erro ao manter posição: {}".format(e))

    def wave_gesture(self):
        """Faz gesto de acenar SINCRONIZADO com a fala"""
        try:
            # Liberar rigidez dos braços temporariamente
            self.motion.setStiffnesses("Arms", 0.8)
            time.sleep(0.2)
            
            # INICIAR movimento de acenar JUNTO com a fala
            self.motion.setAngles("RShoulderPitch", -0.5, 0.6)
            self.motion.setAngles("RShoulderRoll", -0.3, 0.6)
            self.motion.setAngles("RElbowYaw", 0.8, 0.6)
            self.motion.setAngles("RElbowRoll", 0.8, 0.6)
            
            time.sleep(0.8)  # Tempo para posicionar braço
            
            # Acenar ENQUANTO fala
            for i in range(3):
                self.motion.setAngles("RWristYaw", 0.5, 1.2)
                time.sleep(0.25)
                self.motion.setAngles("RWristYaw", -0.5, 1.2)
                time.sleep(0.25)
            
            # Voltar posição normal dos braços
            self.motion.setAngles("RShoulderPitch", 1.5, 0.3)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.3)
            self.motion.setAngles("RElbowYaw", 1.2, 0.3)
            self.motion.setAngles("RElbowRoll", 0.0, 0.3)
            self.motion.setAngles("RWristYaw", 0.0, 0.3)
            
            time.sleep(1)
            
        except Exception as e:
            print("Erro no gesto de acenar: {}".format(e))

    def thoughtful_pose(self):
        """Faz pose pensativa"""
        try:
            self.motion.setStiffnesses("Arms", 0.8)
            time.sleep(0.2)
            
            # Pose pensativa - mão no queixo
            self.motion.setAngles("RShoulderPitch", -0.8, 0.3)
            self.motion.setAngles("RShoulderRoll", -0.2, 0.3)
            self.motion.setAngles("RElbowYaw", 0.5, 0.3)
            self.motion.setAngles("RElbowRoll", 1.4, 0.3)
            
            time.sleep(2)
            
            # Voltar posição normal
            self.motion.setAngles("RShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.2)
            self.motion.setAngles("RElbowYaw", 1.2, 0.2)
            self.motion.setAngles("RElbowRoll", 0.0, 0.2)
            
            time.sleep(1)
            
        except Exception as e:
            print("Erro na pose pensativa: {}".format(e))

    def clap_hands(self):
        """Bate palmas de comemoração"""
        try:
            self.motion.setStiffnesses("Arms", 0.8)
            time.sleep(0.2)
            
            # Posicionar braços para bater palmas
            self.motion.setAngles("LShoulderPitch", -0.5, 0.3)
            self.motion.setAngles("RShoulderPitch", -0.5, 0.3)
            self.motion.setAngles("LShoulderRoll", 0.3, 0.3)
            self.motion.setAngles("RShoulderRoll", -0.3, 0.3)
            self.motion.setAngles("LElbowRoll", -0.8, 0.3)
            self.motion.setAngles("RElbowRoll", 0.8, 0.3)
            
            time.sleep(1)
            
            # Bater palmas
            for i in range(4):
                # Juntar mãos
                self.motion.setAngles("LShoulderRoll", 0.1, 0.8)
                self.motion.setAngles("RShoulderRoll", -0.1, 0.8)
                time.sleep(0.2)
                
                # Separar mãos
                self.motion.setAngles("LShoulderRoll", 0.3, 0.8)
                self.motion.setAngles("RShoulderRoll", -0.3, 0.8)
                time.sleep(0.2)
            
            # Voltar posição normal
            self.motion.setAngles("LShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("RShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("LShoulderRoll", 0.15, 0.2)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.2)
            self.motion.setAngles("LElbowRoll", 0.0, 0.2)
            self.motion.setAngles("RElbowRoll", 0.0, 0.2)
            
            time.sleep(1)
            
        except Exception as e:
            print("Erro ao bater palmas: {}".format(e))

    def nervous_expression(self):
        """Expressão nervosa com LEDs"""
        try:
            # LEDs amarelos para nervosismo
            self.leds.fadeRGB("AllLeds", 0xFFFF00, 0.5)
            time.sleep(0.3)
            self.leds.fadeRGB("AllLeds", 0xFF8000, 0.5)
            time.sleep(0.3)
            self.leds.fadeRGB("AllLeds", 0xFFFF00, 0.5)
            time.sleep(0.3)
            
        except Exception as e:
            print("Erro na expressão nervosa: {}".format(e))

    def listening_gesture(self):
        """Faz gesto de escutar - mão no ouvido"""
        try:
            self.motion.setStiffnesses("Arms", 0.8)
            time.sleep(0.2)
            
            # Levar mão direita ao ouvido direito
            self.motion.setAngles("RShoulderPitch", -0.3, 0.3)
            self.motion.setAngles("RShoulderRoll", -0.8, 0.3)
            self.motion.setAngles("RElbowYaw", 1.5, 0.3)
            self.motion.setAngles("RElbowRoll", 1.2, 0.3)
            self.motion.setAngles("RWristYaw", -0.5, 0.3)
            
            time.sleep(2.5)
            
            # Voltar posição normal
            self.motion.setAngles("RShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.2)
            self.motion.setAngles("RElbowYaw", 1.2, 0.2)
            self.motion.setAngles("RElbowRoll", 0.0, 0.2)
            self.motion.setAngles("RWristYaw", 0.0, 0.2)
            
            time.sleep(1)
            
        except Exception as e:
            print("Erro no gesto de escutar: {}".format(e))

    def pointing_gesture(self):
        """Aponta para a câmera da cabeça - ALTURA DO OMBRO"""
        try:
            self.motion.setStiffnesses("Arms", 0.8)
            time.sleep(0.2)
            
            # Apontar com braço esquerdo - ALTURA REDUZIDA (ombro)
            self.motion.setAngles("LShoulderPitch", -0.5, 0.3)  # Menos elevado
            self.motion.setAngles("LShoulderRoll", 0.3, 0.3)   # Ajustado
            self.motion.setAngles("LElbowYaw", -0.5, 0.3)      # Ajustado
            self.motion.setAngles("LElbowRoll", -0.3, 0.3)     # Menos dobrado
            self.motion.setAngles("LWristYaw", 0.0, 0.3)
            
            time.sleep(2.5)  # Manter apontando por mais tempo
            
            # Voltar posição normal
            self.motion.setAngles("LShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("LShoulderRoll", 0.15, 0.2)
            self.motion.setAngles("LElbowYaw", -1.2, 0.2)
            self.motion.setAngles("LElbowRoll", 0.0, 0.2)
            self.motion.setAngles("LWristYaw", 0.0, 0.2)
            
            time.sleep(1)
            
        except Exception as e:
            print("Erro no gesto de apontar: {}".format(e))

    def wait_for_head_touch(self):
        """Aguarda toque na cabeça para iniciar"""
        try:
            print("Aguardando toque na cabeça...")
            
            # Aguardar toque
            timeout = 300  # 5 minutos de timeout
            start_time = time.time()
            
            while time.time() - start_time < timeout:
                try:
                    # Verificar se houve toque na cabeça
                    touch_data = self.memory.getData("Device/SubDeviceList/Head/Touch/Front/Sensor/Value")
                    middle_touch = self.memory.getData("Device/SubDeviceList/Head/Touch/Middle/Sensor/Value")
                    rear_touch = self.memory.getData("Device/SubDeviceList/Head/Touch/Rear/Sensor/Value")
                    
                    if (touch_data and touch_data > 0.5) or \
                       (middle_touch and middle_touch > 0.5) or \
                       (rear_touch and rear_touch > 0.5):
                        print("✓ Toque detectado na cabeça!")
                        
                        # Feedback imediato
                        self.leds.fadeRGB("AllLeds", 0x00FF00, 0.5)
                        time.sleep(0.5)
                        
                        return True
                    
                    time.sleep(0.5)
                    
                except Exception as e:
                    print("Erro ao verificar toque: {}".format(e))
                    time.sleep(1)
            
            print("⚠ Timeout - nenhum toque detectado")
            return False
            
        except Exception as e:
            print("Erro ao aguardar toque: {}".format(e))
            return False

    def initial_presentation(self):
        """Apresentação inicial completa - SEM demonstrações de sentar/andar"""
        try:
            print("Iniciando apresentação...")
            
            # LEDs de apresentação
            self.leds.fadeRGB("AllLeds", 0x0000FF, 1.0)
            
            # Apresentação pessoal
            message = "Olá! Eu sou o robô NAO do laboratório de aprendizagem robótica do campus avançado de Natal!"
            self.tts.say(message)
            
            time.sleep(1)
            
            # Acenar SINCRONIZADO - iniciar gesto JUNTO com a fala
            message2 = "Seja muito bem-vindo!"
            # Iniciar gesto antes da fala para sincronizar
            self.motion.setStiffnesses("Arms", 0.8)
            self.motion.setAngles("RShoulderPitch", -0.5, 0.6)
            self.motion.setAngles("RShoulderRoll", -0.3, 0.6)
            self.motion.setAngles("RElbowYaw", 0.8, 0.6)
            self.motion.setAngles("RElbowRoll", 0.8, 0.6)
            
            # Falar E acenar ao mesmo tempo
            self.tts.post.say(message2)  # Fala em paralelo
            time.sleep(0.5)
            
            # Acenar durante a fala
            for i in range(3):
                self.motion.setAngles("RWristYaw", 0.5, 1.2)
                time.sleep(0.3)
                self.motion.setAngles("RWristYaw", -0.5, 1.2)
                time.sleep(0.3)
            
            # Aguardar fala terminar e voltar braço
            time.sleep(1)
            self.motion.setAngles("RShoulderPitch", 1.5, 0.3)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.3)
            self.motion.setAngles("RElbowYaw", 1.2, 0.3)
            self.motion.setAngles("RElbowRoll", 0.0, 0.3)
            self.motion.setAngles("RWristYaw", 0.0, 0.3)
            
            time.sleep(1)
            
            # Apresentar habilidades sem demonstrar
            self.tts.say("Eu sei fazer várias coisas! Sei andar, sentar, falar e escutar muito bem!")
            
            time.sleep(0.8)
            
            # Apenas demonstrar escutar
            self.tts.say("Olhem só como eu escuto...")
            time.sleep(0.5)
            self.listening_gesture()
            
            time.sleep(1)
            
            # Explicar como usar os cartões
            message = "Agora vou ensinar como usar os cartões comigo! Prestem atenção!"
            self.tts.say(message)
            
            time.sleep(1)
            
            # Apontar para a câmera - altura do ombro
            self.tts.say("Vejam, aqui na minha testa está a minha câmera")
            self.pointing_gesture()
            
            time.sleep(0.5)
            
            message = "Para eu conseguir ler os cartões, mostrem bem aqui na frente, mais ou menos uns 30 centímetros de distância"
            self.tts.say(message)
            
            # Gesto demonstrativo com as duas mãos - altura do ombro
            self.motion.setStiffnesses("Arms", 0.8)
            
            # Posicionar braços - ALTURA REDUZIDA
            self.motion.setAngles("LShoulderPitch", -0.3, 0.3)  # Menos elevado
            self.motion.setAngles("RShoulderPitch", -0.3, 0.3)  # Menos elevado
            self.motion.setAngles("LShoulderRoll", 0.3, 0.3)    # Ajustado
            self.motion.setAngles("RShoulderRoll", -0.3, 0.3)   # Ajustado
            self.motion.setAngles("LElbowRoll", -0.5, 0.3)      # Menos dobrado
            self.motion.setAngles("RElbowRoll", 0.5, 0.3)       # Menos dobrado
            
            time.sleep(3)
            
            # Voltar braços ao normal
            self.motion.setAngles("LShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("RShoulderPitch", 1.5, 0.2)
            self.motion.setAngles("LShoulderRoll", 0.15, 0.2)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.2)
            self.motion.setAngles("LElbowRoll", 0.0, 0.2)
            self.motion.setAngles("RElbowRoll", 0.0, 0.2)
            
            time.sleep(1)
            
            message = "Mantenham o cartão parado por alguns segundos para eu conseguir ler. Agora estou pronto!"
            self.tts.say(message)
            
            self.interaction_started = True
            return True
            
        except Exception as e:
            print("Erro na apresentação inicial: {}".format(e))
            return False

    def stand_up_and_present(self):
        """Se levanta e faz apresentação inicial"""
        try:
            print("Levantando e iniciando apresentação...")
            
            # Garantir que está em pé
            current_posture = self.posture.getPosture()
            if current_posture != "Stand":
                self.leds.fadeRGB("AllLeds", 0x00FFFF, 1.0)
                self.tts.say("Opa! Deixe-me me levantar primeiro!")
                
                self.posture.goToPosture("Stand", 0.8)
                time.sleep(3)
            
            # Fazer apresentação completa
            success = self.initial_presentation()
            
            if success:
                # Preparar para leitura de QR codes
                self.disable_autonomous_behaviors()
                self.fix_head_position_for_qr()
                
                self.tts.say("Agora mostrem o primeiro cartão!")
            
            return success
            
        except Exception as e:
            print("Erro ao levantar e apresentar: {}".format(e))
            return False

    def action_hello(self):
        """Ação para QR 'olá' - com gesto SINCRONIZADO"""
        try:
            print("Executando ação: Olá")
            
            # Manter postura atual (pode estar sentado ou em pé)
            # Apenas garantir cabeça fixa
            self.maintain_head_position()
            
            self.leds.fadeRGB("AllLeds", 0x0000FF, 1.0)
            
            # Gesto e fala SINCRONIZADOS
            message = "Olá! Que bom ver você aqui! Espero que esteja se divertindo comigo!"
            
            # Iniciar gesto ANTES da fala
            self.motion.setStiffnesses("Arms", 0.8)
            self.motion.setAngles("RShoulderPitch", -0.5, 0.6)
            self.motion.setAngles("RShoulderRoll", -0.3, 0.6)
            self.motion.setAngles("RElbowYaw", 0.8, 0.6)
            self.motion.setAngles("RElbowRoll", 0.8, 0.6)
            
            # Falar em paralelo
            self.tts.post.say(message)
            time.sleep(0.5)
            
            # Acenar durante a fala
            for i in range(3):
                self.motion.setAngles("RWristYaw", 0.5, 1.2)
                time.sleep(0.3)
                self.motion.setAngles("RWristYaw", -0.5, 1.2)
                time.sleep(0.3)
            
            # Aguardar fala terminar e voltar braço
            time.sleep(1)
            self.motion.setAngles("RShoulderPitch", 1.5, 0.3)
            self.motion.setAngles("RShoulderRoll", -0.15, 0.3)
            self.motion.setAngles("RElbowYaw", 1.2, 0.3)
            self.motion.setAngles("RElbowRoll", 0.0, 0.3)
            self.motion.setAngles("RWristYaw", 0.0, 0.3)
            
            # Garantir que a cabeça permanece fixa
            self.maintain_head_position()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação olá: {}".format(e))
            return False

    def action_sit(self):
        """Ação para QR 'sentar'"""
        try:
            print("Executando ação: Sentar")
            
            # Se já estiver sentado, apenas falar
            if self.posture.getPosture() == "Sit":
                self.leds.fadeRGB("AllLeds", 0x00FF00, 1.0)
                self.tts.say("Já estou sentado! Que tal outro cartão?")
                self.maintain_head_position()
                self.cards_shown += 1
                return True
            
            # Se estiver em pé, sentar
            self.leds.fadeRGB("AllLeds", 0x00FF00, 1.0)
            
            self.tts.say("Ótimo! Estava mesmo um pouco cansado, agora vou sentar")
            
            time.sleep(1)
            
            # Temporariamente liberar controle da cabeça para sentar
            self.motion.setStiffnesses("Head", 0.6)
            
            # Sentar
            self.posture.goToPosture("Sit", 0.8)
            
            time.sleep(2)
            
            # SEMPRE retravar a cabeça após qualquer movimento
            self.fix_head_position_for_qr()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação sentar: {}".format(e))
            return False

    def action_walk(self):
        """Ação para QR 'andar'"""
        try:
            print("Executando ação: Andar")
            
            # Se estiver sentado, levantar primeiro
            if self.posture.getPosture() != "Stand":
                self.posture.goToPosture("Stand", 0.8)
                time.sleep(2)
            
            self.leds.fadeRGB("AllLeds", 0xFF00FF, 1.0)
            
            self.tts.say("Que legal! Agora vou dar uma voltinha para vocês!")
            
            time.sleep(1)
            
            # Temporariamente liberar controle da cabeça para andar
            self.motion.setStiffnesses("Head", 0.6)
            
            # Andar para frente por 3 segundos
            self.motion.moveToward(0.3, 0, 0)  # x, y, theta
            time.sleep(3)
            self.motion.stopMove()
            
            time.sleep(1)
            
            # SEMPRE retravar a cabeça após qualquer movimento
            self.fix_head_position_for_qr()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação andar: {}".format(e))
            return False

    def action_robotics(self):
        """Ação para QR 'robótica'"""
        try:
            print("Executando ação: Robótica")
            
            # Manter postura atual, apenas garantir cabeça fixa
            self.maintain_head_position()
            
            self.leds.fadeRGB("AllLeds", 0x800080, 1.0)
            
            self.thoughtful_pose()
            
            message = "UAU! Agora vocês me pegaram! Querem que eu soletre robótica? Vamos lá então!"
            self.tts.say(message)
            
            time.sleep(1)
            
            # Soletrar com pausas
            spelling = ["R", "O", "B", "acento agudo no O", "T", "I", "C", "A"]
            
            for letter in spelling:
                self.tts.say(letter)
                time.sleep(0.8)
            
            time.sleep(0.5)
            self.tts.say("ROBÓTICA!")
            
            # Garantir que a cabeça permanece fixa
            self.maintain_head_position()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação robótica: {}".format(e))
            return False

    def action_math(self):
        """Ação para QR 'soma' ou '7+2'"""
        try:
            print("Executando ação: Matemática")
            
            # Manter postura atual, apenas garantir cabeça fixa
            self.maintain_head_position()
            
            self.nervous_expression()
            
            message = "Ai, matemática! Não é o meu forte... Mas vamos tentar! Sete mais dois... Eu acho que é... nove!"
            self.tts.say(message)
            
            time.sleep(1)
            
            # Comemorar com palmas
            self.leds.fadeRGB("AllLeds", 0x00FF00, 1.0)
            self.clap_hands()
            
            # Garantir que a cabeça permanece fixa após palmas
            self.maintain_head_position()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação matemática: {}".format(e))
            return False
            self.motion.stopMove()
            
            time.sleep(1)
            
            # Retravar a cabeça após andar
            self.fix_head_position_for_qr()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação andar: {}".format(e))
            return False

    def action_robotics(self):
        """Ação para QR 'robótica'"""
        try:
            print("Executando ação: Robótica")
            
            # Se levantar antes de executar a ação
            if self.posture.getPosture() != "Stand":
                self.posture.goToPosture("Stand", 0.8)
                time.sleep(2)
                self.fix_head_position_for_qr()
            
            self.leds.fadeRGB("AllLeds", 0x800080, 1.0)
            
            self.thoughtful_pose()
            
            message = "UAU! Agora vocês me pegaram! Querem que eu soletre robótica? Vamos lá então!"
            self.tts.say(message)
            
            time.sleep(1)
            
            # Soletrar com pausas
            spelling = ["R", "O", "B", "acento agudo no O", "T", "I", "C", "A"]
            
            for letter in spelling:
                self.tts.say(letter)
                time.sleep(0.8)
            
            time.sleep(0.5)
            self.tts.say("ROBÓTICA!")
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação robótica: {}".format(e))
            return False

    def action_math(self):
        """Ação para QR 'soma' ou '7+2'"""
        try:
            print("Executando ação: Matemática")
            
            # Se levantar antes de executar a ação
            if self.posture.getPosture() != "Stand":
                self.posture.goToPosture("Stand", 0.8)
                time.sleep(2)
                self.fix_head_position_for_qr()
            
            self.nervous_expression()
            
            message = "Ai, matemática! Não é o meu forte... Mas vamos tentar! Sete mais dois... Eu acho que é... nove!"
            self.tts.say(message)
            
            time.sleep(1)
            
            # Comemorar com palmas
            self.leds.fadeRGB("AllLeds", 0x00FF00, 1.0)
            self.clap_hands()
            
            self.cards_shown += 1
            return True
            
        except Exception as e:
            print("Erro na ação matemática: {}".format(e))
            return False

    def farewell(self):
        """Despedida final"""
        try:
            print("Executando despedida")
            self.leds.fadeRGB("AllLeds", 0x0000FF, 1.0)
            
            self.tts.say("Foi muito divertido brincar com vocês! Até a próxima!")
            
            self.wave_gesture()
            
            time.sleep(2)
            
        except Exception as e:
            print("Erro na despedida: {}".format(e))

    def read_qr_and_execute(self, timeout=30):
        """Lê QR code e executa ação correspondente"""
        try:
            self.barcode.subscribe("qr_interactive")
            self.memory.insertData("BarcodeReader/BarcodeDetected", [])
            
            attempts = 0
            max_attempts = timeout
            
            print("Aguardando QR code...")
            
            while attempts < max_attempts:
                try:
                    # Manter posição da cabeça
                    if attempts % 5 == 0:
                        self.maintain_head_position()
                    
                    # Verificar detecção
                    barcode_data = self.memory.getData("BarcodeReader/BarcodeDetected")
                    
                    if barcode_data and len(barcode_data) > 0:
                        for item in barcode_data:
                            if len(item) >= 2:
                                qr_text = item[0].lower().strip()
                                print("✓ QR DETECTADO: {}".format(qr_text))
                                
                                # Executar ação correspondente
                                if qr_text in self.qr_actions:
                                    success = self.qr_actions[qr_text]()
                                    self.barcode.unsubscribe("qr_interactive")
                                    return qr_text, success
                                else:
                                    print("QR não reconhecido: {}".format(qr_text))
                                    self.tts.say("Desculpe, não reconheço esse comando.")
                                    self.barcode.unsubscribe("qr_interactive")
                                    return qr_text, False
                    
                    attempts += 1
                    time.sleep(1)
                    
                except Exception as e:
                    print("Erro no ciclo de leitura: {}".format(e))
                    time.sleep(1)
            
            print("⚠ Timeout na leitura")
            self.barcode.unsubscribe("qr_interactive")
            return None, False
            
        except Exception as e:
            print("Erro na leitura: {}".format(e))
            return None, False

    def restore_autonomous_behaviors(self):
        """Restaura comportamentos automáticos após interação"""
        try:
            print("Restaurando comportamentos automáticos...")
            
            if self.autonomous_services:
                try:
                    self.autonomous_life.setState("interactive")
                    print("✓ Vida autônoma restaurada")
                except:
                    pass
                
                try:
                    self.background_movement.setEnabled(True)
                    print("✓ Movimentos de fundo restaurados")
                except:
                    pass
                
                try:
                    self.basic_awareness.setEnabled(True)
                    print("✓ Basic Awareness restaurado")
                except:
                    pass
            
            self.motion.setStiffnesses("Head", 0.6)
            print("✓ Rigidez da cabeça normalizada")
            
        except Exception as e:
            print("Erro ao restaurar: {}".format(e))

    def run_interactive_session(self):
        """Executa sessão interativa completa"""
        try:
            print("=== NAO QR INTERATIVO - SESSÃO INICIADA ===")
            
            # Iniciar sentado aguardando toque
            self.leds.fadeRGB("AllLeds", 0x800080, 1.0)
            print("Posicionando NAO sentado e aguardando toque na cabeça...")
            
            # Garantir postura inicial sentado
            current_posture = self.posture.getPosture()
            if current_posture != "Sit":
                self.posture.goToPosture("Sit", 0.8)
                time.sleep(3)
            
            self.tts.say("Olá! Toquem levemente na minha cabeça para começarmos!")
            
            # Aguardar toque na cabeça
            touch_detected = self.wait_for_head_touch()
            
            if not touch_detected:
                print("Nenhum toque detectado - encerrando")
                self.tts.say("Parece que ninguém quer brincar comigo hoje. Até mais!")
                return
            
            # Se levantar e fazer apresentação
            success = self.stand_up_and_present()
            
            if not success:
                print("Erro na apresentação inicial")
                return
            
            # Loop principal da interação
            max_interactions = 10  # Limite de segurança
            
            while self.cards_shown < max_interactions:
                print("--- Aguardando próximo QR code ({} cartões mostrados) ---".format(self.cards_shown))
                
                # Verificar se já atingiu o mínimo de cartões
                if self.cards_shown >= self.min_cards_required:
                    # Dar opção de continuar ou finalizar
                    self.tts.say("Vocês já mostraram vários cartões! Querem mostrar mais algum ou já chega por hoje?")
                    timeout = 15  # Tempo menor para decisão
                else:
                    self.tts.say("Mostrem outro cartão!")
                    timeout = 30
                
                # Ler próximo QR
                qr_data, success = self.read_qr_and_execute(timeout)
                
                if qr_data is None:
                    if self.cards_shown >= self.min_cards_required:
                        print("Tempo esgotado - finalizando sessão")
                        break
                    else:
                        print("Timeout - tentando novamente")
                        self.tts.say("Não consegui ver nenhum cartão. Vamos tentar de novo!")
                        continue
                
                if success:
                    print("✓ Interação {} concluída com '{}'".format(self.cards_shown, qr_data))
                    
                    # Pequena pausa entre interações
                    time.sleep(1.5)
                    
                    # Verificar se deve finalizar
                    if self.cards_shown >= self.min_cards_required:
                        # Chance de finalizar naturalmente após o mínimo
                        if self.cards_shown >= 4:  # Finalizar após 4 cartões
                            print("Limite de cartões atingido - finalizando")
                            break
                else:
                    print("⚠ Falha na execução da ação")
                    
                # Limpar dados anteriores
                self.memory.insertData("BarcodeReader/BarcodeDetected", [])
            
            # Despedida final
            self.farewell()
            print("✓ Sessão interativa concluída com {} cartões apresentados".format(self.cards_shown))
            
        except KeyboardInterrupt:
            print("Sessão interrompida pelo usuário")
        except Exception as e:
            print("Erro na sessão interativa: {}".format(e))
        finally:
            self.restore_autonomous_behaviors()
            self.leds.off("AllLeds")

    def cleanup(self):
        """Limpeza final"""
        try:
            self.barcode.unsubscribe("qr_interactive")
        except:
            pass
        
        self.restore_autonomous_behaviors()
        self.leds.off("AllLeds")
        print("✓ Limpeza concluída")


if __name__ == "__main__":
    print("🤖 Iniciando NAO QR Interativo...")
    print("📍 Verificando conexão com NAO...")
    
    try:
        print("🔌 Tentando conectar aos serviços NAO...")
        nao = NAOInteractiveQR()
        print("✅ Conexão estabelecida com sucesso!")
        
        print("🎮 Iniciando sessão interativa...")
        nao.run_interactive_session()
        
        print("🧹 Executando limpeza...")
        nao.cleanup()
        print("✅ Programa finalizado com sucesso!")
        
    except KeyboardInterrupt:
        print("\n⚠️ Programa interrompido pelo usuário")
    except Exception as e:
        print("❌ ERRO PRINCIPAL: {}".format(e))
        print("📋 Possíveis causas:")
        print("   - NAOqi não está rodando")
        print("   - Endereço IP incorreto")
        print("   - Porta 9559 bloqueada")
        print("   - Serviços NAO não iniciados")
        print("   - Problema de rede")
        
        print("\n🔧 Soluções:")
        print("   1. Verifique se o NAO está ligado")
        print("   2. Confirme o IP: nao status")
        print("   3. Reinicie os serviços: nao restart")
        print("   4. Teste conexão: ping 127.0.0.1")