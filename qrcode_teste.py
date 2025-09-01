#!/usr/bin/env python
# -*- coding: utf-8 -*-

# NAO QR CODE - CABEÇA COMPLETAMENTE FIXA DURANTE LEITURA

from naoqi import ALProxy
import time

class NAOFixedHeadQR:
    def __init__(self):
        """Inicializa todos os serviços"""
        try:
            self.barcode = ALProxy("ALBarcodeReader", "127.0.0.1", 9559)
            self.memory = ALProxy("ALMemory", "127.0.0.1", 9559)
            self.tts = ALProxy("ALTextToSpeech", "127.0.0.1", 9559)
            self.leds = ALProxy("ALLeds", "127.0.0.1", 9559)
            self.motion = ALProxy("ALMotion", "127.0.0.1", 9559)
            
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
            
            print("✓ Serviços principais conectados")
            
        except Exception as e:
            print("Erro na conexão: {}".format(e))
            raise

    def disable_autonomous_behaviors(self):
        """Desabilita TODOS os comportamentos automáticos que mexem a cabeça"""
        try:
            print("Desabilitando movimentos automáticos...")
            
            if self.autonomous_services:
                # Parar vida autônoma
                try:
                    if self.autonomous_life.getState() != "disabled":
                        self.autonomous_life.setState("disabled")
                        print("✓ Vida autônoma desabilitada")
                except Exception as e:
                    print("⚠ Erro ao desabilitar vida autônoma: {}".format(e))
                
                # Parar movimentos de fundo
                try:
                    self.background_movement.setEnabled(False)
                    print("✓ Movimentos de fundo desabilitados")
                except Exception as e:
                    print("⚠ Erro movimentos de fundo: {}".format(e))
                
                # Parar awareness
                try:
                    if self.basic_awareness.isEnabled():
                        self.basic_awareness.setEnabled(False)
                        print("✓ Basic Awareness desabilitado")
                except Exception as e:
                    print("⚠ Erro Basic Awareness: {}".format(e))
            
            # Parar TODOS os movimentos ativos
            try:
                self.motion.stopMove()
                print("✓ Movimentos ativos parados")
            except:
                pass
            
            # Garantir rigidez MÁXIMA na cabeça
            self.motion.setStiffnesses("Head", 1.0)  # Rigidez máxima
            print("✓ Rigidez máxima aplicada à cabeça")
            
            time.sleep(0.5)  # Aguardar estabilizar
            
        except Exception as e:
            print("Erro ao desabilitar comportamentos: {}".format(e))

    def fix_head_position_for_qr(self):
        """Fixa a cabeça em posição ideal para QR e TRAVA"""
        try:
            print("Fixando posição da cabeça...")
            
            # Posição ideal para QR code
            head_yaw = 0.0      # Olhar para frente
            head_pitch = 0.15   # Ligeiramente para baixo (melhor para cartões)
            
            # Movimento LENTO e preciso para posição
            self.motion.setAngles("HeadYaw", head_yaw, 0.1)    # Muito devagar
            self.motion.setAngles("HeadPitch", head_pitch, 0.1) # Muito devagar
            
            time.sleep(2)  # Aguardar chegar na posição
            
            # TRAVAR a posição - rigidez TOTAL
            self.motion.setStiffnesses("HeadYaw", 1.0)
            self.motion.setStiffnesses("HeadPitch", 1.0)
            
            # Confirmar posição exata
            self.motion.setAngles("HeadYaw", head_yaw, 0.05)
            self.motion.setAngles("HeadPitch", head_pitch, 0.05)
            
            time.sleep(1)
            
            print("✓ Cabeça TRAVADA na posição de leitura")
            print("  - Yaw: {} (frente)".format(head_yaw))
            print("  - Pitch: {} (ligeiramente baixo)".format(head_pitch))
            
        except Exception as e:
            print("Erro ao fixar cabeça: {}".format(e))

    def maintain_head_position(self):
        """Força a cabeça a manter a posição durante toda a leitura"""
        try:
            # Posição alvo
            target_yaw = 0.0
            target_pitch = 0.15
            
            # Verificar e corrigir posição atual
            current_yaw = self.motion.getAngles("HeadYaw", True)[0]
            current_pitch = self.motion.getAngles("HeadPitch", True)[0]
            
            # Se desviou mais que 0.05 radianos, corrigir
            if abs(current_yaw - target_yaw) > 0.05:
                self.motion.setAngles("HeadYaw", target_yaw, 0.3)
                print("Corrigindo Yaw: {} -> {}".format(current_yaw, target_yaw))
            
            if abs(current_pitch - target_pitch) > 0.05:
                self.motion.setAngles("HeadPitch", target_pitch, 0.3)
                print("Corrigindo Pitch: {} -> {}".format(current_pitch, target_pitch))
            
        except Exception as e:
            print("Erro ao manter posição: {}".format(e))

    def read_qr_with_fixed_head(self):
        """Lê QR code mantendo cabeça completamente fixa"""
        try:
            print("=== LEITURA QR COM CABEÇA FIXA ===")
            
            # Ativar detecção
            self.barcode.subscribe("qr_fixed_head")
            self.memory.insertData("BarcodeReader/BarcodeDetected", [])
            
            # Instruções
            self.leds.fadeRGB("AllLeds", 0x00FF00, 1.0)
            self.tts.say("Minha cabeça está fixa na posição. Mostre o QR code bem aqui na frente!")
            
            attempts = 0
            max_attempts = 60
            
            print("Iniciando leitura com cabeça fixa...")
            print("Cabeça NÃO vai se mover durante a leitura")
            
            while attempts < max_attempts:
                try:
                    # MANTER posição fixa (verifica a cada ciclo)
                    if attempts % 5 == 0:  # A cada 5 segundos, verificar posição
                        self.maintain_head_position()
                    
                    # Verificar detecção
                    barcode_data = self.memory.getData("BarcodeReader/BarcodeDetected")
                    
                    if barcode_data and len(barcode_data) > 0:
                        for item in barcode_data:
                            if len(item) >= 2:
                                qr_text = item[0]
                                print("✓ QR DETECTADO: {}".format(qr_text))
                                
                                # Sucesso - sem mover a cabeça!
                                self.leds.fadeRGB("AllLeds", 0x0000FF, 0.5)
                                self.tts.say("Perfeito! QR code lido com sucesso!")
                                
                                self.barcode.unsubscribe("qr_fixed_head")
                                return qr_text
                    
                    # Orientações sem mover cabeça
                    if attempts == 10:
                        self.tts.say("Chegue mais perto! Minha cabeça está na posição certa.")
                    elif attempts == 20:
                        self.tts.say("Mantenha o cartão bem firme na minha frente!")
                    elif attempts == 30:
                        self.tts.say("Quase lá! Continue na mesma altura!")
                    elif attempts == 40:
                        self.tts.say("Você consegue! Bem aqui na frente!")
                    
                    attempts += 1
                    time.sleep(1)
                    
                except Exception as e:
                    print("Erro no ciclo de leitura: {}".format(e))
                    time.sleep(1)
            
            # Timeout
            print("⚠ Timeout na leitura")
            self.tts.say("Vamos tentar de novo em outro momento!")
            self.barcode.unsubscribe("qr_fixed_head")
            return None
            
        except Exception as e:
            print("Erro na leitura com cabeça fixa: {}".format(e))
            return None

    def restore_autonomous_behaviors(self):
        """Restaura comportamentos automáticos após leitura"""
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
            
            # Rigidez normal
            self.motion.setStiffnesses("Head", 0.6)
            print("✓ Rigidez da cabeça normalizada")
            
        except Exception as e:
            print("Erro ao restaurar: {}".format(e))

    def run_fixed_head_interaction(self):
        """Executa interação completa com cabeça fixa"""
        try:
            print("=== NAO QR - CABEÇA TOTALMENTE FIXA ===")
            
            # 1. Saudação inicial
            self.leds.fadeRGB("AllLeds", 0x0000FF, 1.0)
            self.tts.say("Olá! Vou posicionar minha cabeça para ler seu QR code!")
            
            # 2. Desabilitar TODOS os movimentos automáticos
            self.disable_autonomous_behaviors()
            
            # 3. Fixar cabeça na posição ideal
            self.fix_head_position_for_qr()
            
            # 4. Avisar que está pronto
            self.tts.say("Pronto! Minha cabeça está fixa. Mostre o cartão bem aqui!")
            
            # 5. Ler QR code com cabeça TRAVADA
            qr_data = self.read_qr_with_fixed_head()
            
            if qr_data:
                print("✓ SUCESSO! QR lido: {}".format(qr_data))
                self.tts.say("Ótimo! Consegui ler todas as informações!")
                return qr_data
            else:
                print("⚠ Falha na leitura")
                return None
            
        except KeyboardInterrupt:
            print("Interrompido pelo usuário")
            return None
        except Exception as e:
            print("Erro na interação: {}".format(e))
            return None
        finally:
            # SEMPRE restaurar comportamentos ao final
            self.restore_autonomous_behaviors()
            self.leds.off("AllLeds")

    def cleanup(self):
        """Limpeza final"""
        try:
            self.barcode.unsubscribe("qr_fixed_head")
        except:
            pass
        
        self.restore_autonomous_behaviors()
        self.leds.off("AllLeds")
        print("✓ Limpeza concluída")

if __name__ == "__main__":
    try:
        print("Iniciando NAO com cabeça COMPLETAMENTE FIXA...")
        
        nao = NAOFixedHeadQR()
        result = nao.run_fixed_head_interaction()
        
        if result:
            print("✓ QR CODE LIDO COM SUCESSO!")
            print("Dados: {}".format(result))
        else:
            print("⚠ Não foi possível ler o QR code")
        
        nao.cleanup()
        
    except Exception as e:
        print("Erro principal: {}".format(e))
        print("Verifique se todos os serviços estão funcionando")