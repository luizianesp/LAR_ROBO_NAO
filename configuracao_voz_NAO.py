# -*- coding: utf-8 -*-
"""
Configurações de Voz para robô NAO - Python 2.7
Autor: Assistant
Descrição: Como personalizar a voz do NAO (tom, velocidade, volume, sotaque)
"""

import qi
import time

class NAOVoiceConfig:
    def __init__(self, ip="172.16.60.66", port=9559):
        """
        Inicializa conexão com NAO para configurar voz
        """
        try:
            self.session = qi.Session()
            self.session.connect("tcp://" + ip + ":" + str(port))
            self.tts = self.session.service("ALTextToSpeech")
            print("Conectado ao NAO com sucesso!")
        except Exception as e:
            print("Erro ao conectar:", str(e))
    
    def list_available_voices(self):
        """
        Lista todas as vozes disponíveis no sistema
        """
        print("\n=== VOZES DISPONÍVEIS ===")
        try:
            voices = self.tts.getAvailableVoices()
            for i, voice in enumerate(voices):
                print("%d. %s" % (i+1, voice))
            return voices
        except Exception as e:
            print("Erro ao listar vozes:", str(e))
            return []
    
    def list_available_languages(self):
        """
        Lista idiomas disponíveis
        """
        print("\n=== IDIOMAS DISPONÍVEIS ===")
        try:
            languages = self.tts.getAvailableLanguages()
            for i, lang in enumerate(languages):
                print("%d. %s" % (i+1, lang))
            return languages
        except Exception as e:
            print("Erro ao listar idiomas:", str(e))
            return []
    
    def set_voice_parameters(self, voice_name=None, speed=50, pitch=50, volume=80):
        """
        Configura parâmetros da voz
        
        Args:
            voice_name (str): Nome da voz específica
            speed (int): Velocidade (0-100) - 50 é padrão
            pitch (int): Tom/altura (0-100) - 50 é padrão  
            volume (int): Volume (0-100) - 80 é padrão
        """
        try:
            print("\n=== CONFIGURANDO VOZ ===")
            
            # Define voz específica se fornecida
            if voice_name:
                self.tts.setVoice(voice_name)
                print("Voz definida: %s" % voice_name)
            
            # Configura velocidade (0.5 a 4.0, onde 1.0 é normal)
            speed_value = 0.5 + (speed / 100.0) * 3.5
            self.tts.setParameter("speed", speed_value)
            print("Velocidade: %d%% (%.2f)" % (speed, speed_value))
            
            # Configura pitch/tom (0.5 a 4.0, onde 1.0 é normal)
            pitch_value = 0.5 + (pitch / 100.0) * 3.5
            self.tts.setParameter("pitchShift", pitch_value)
            print("Tom: %d%% (%.2f)" % (pitch, pitch_value))
            
            # Configura volume (0.0 a 1.0)
            volume_value = volume / 100.0
            self.tts.setVolume(volume_value)
            print("Volume: %d%% (%.2f)" % (volume, volume_value))
            
        except Exception as e:
            print("Erro ao configurar voz:", str(e))
    
    def test_voice_variations(self):
        """
        Testa diferentes configurações de voz
        """
        test_text = "Olá! Esta é minha nova voz. Como você acha que está soando agora?"
        
        print("\n=== TESTANDO VARIAÇÕES DE VOZ ===")
        
        # Teste 1: Voz aguda e rápida
        print("1. Testando: Voz AGUDA e RÁPIDA...")
        self.set_voice_parameters(speed=80, pitch=80, volume=90)
        self.tts.say(test_text)
        time.sleep(1)
        
        # Teste 2: Voz grave e lenta
        print("2. Testando: Voz GRAVE e LENTA...")
        self.set_voice_parameters(speed=30, pitch=20, volume=90)
        self.tts.say(test_text)
        time.sleep(1)
        
        # Teste 3: Voz normal
        print("3. Testando: Voz NORMAL...")
        self.set_voice_parameters(speed=50, pitch=50, volume=80)
        self.tts.say(test_text)
        time.sleep(1)
        
        # Teste 4: Voz robótica
        print("4. Testando: Voz ROBÓTICA...")
        self.set_voice_parameters(speed=60, pitch=30, volume=95)
        self.tts.say("Eu sou um robô. Esta é minha voz mais robótica.")
        time.sleep(1)
    
    def set_language_and_voice(self, language="Portuguese", voice_preference="female"):
        """
        Configura idioma e preferência de voz
        
        Args:
            language (str): Idioma desejado
            voice_preference (str): "male", "female" ou nome específico
        """
        
        try:
            print("\n=== CONFIGURANDO IDIOMA E VOZ ===")
            
            # 1. Verifica se o idioma está disponível
            available_languages = self.tts.getAvailableLanguages()
            if language not in available_languages:
                print("Erro: O idioma '%s' não está instalado no robô." % language)
                print("Idiomas disponíveis:", available_languages)
                return
            
            # 2. Define o idioma
            self.tts.setLanguage(language)
            print("Idioma definido: %s" % language)
            
            # Lista vozes disponíveis para o idioma
            voices = self.tts.getAvailableVoices()
            
            # Tenta encontrar uma voz adequada
            selected_voice = None
            for voice in voices:
                voice_lower = voice.lower()
                if voice_preference.lower() in voice_lower or language.lower() in voice_lower:
                    selected_voice = voice
                    break
            
            if selected_voice:
                self.tts.setVoice(selected_voice)
                print("Voz selecionada: %s" % selected_voice)
            else:
                print("Usando voz padrão do sistema")
                
        except Exception as e:
            print("Erro ao configurar idioma/voz:", str(e))
    
    def create_voice_profiles(self):
        """
        Cria perfis de voz predefinidos
        """
        profiles = {
            "criança": {"speed": 70, "pitch": 75, "volume": 85},
            "adulto": {"speed": 50, "pitch": 50, "volume": 80},
            "idoso": {"speed": 40, "pitch": 35, "volume": 90},
            "robô": {"speed": 60, "pitch": 25, "volume": 95},
            "animado": {"speed": 75, "pitch": 70, "volume": 95},
            "calmo": {"speed": 35, "pitch": 45, "volume": 75}
        }
        
        print("\n=== PERFIS DE VOZ DISPONÍVEIS ===")
        for name, params in profiles.items():
            print("%s: Velocidade=%d, Tom=%d, Volume=%d" % 
                  (name.upper(), params["speed"], params["pitch"], params["volume"]))
        
        return profiles
    
    def apply_voice_profile(self, profile_name):
        """
        Aplica um perfil de voz específico
        """
        profiles = self.create_voice_profiles()
        
        if profile_name in profiles:
            params = profiles[profile_name]
            self.set_voice_parameters(
                speed=params["speed"],
                pitch=params["pitch"], 
                volume=params["volume"]
            )
            
            # Testa o perfil
            test_texts = {
                "criança": "Oi! Eu sou um robô criança! Vamos brincar?",
                "adulto": "Olá. Meu nome é NAO e estou aqui para ajudá-lo.",
                "idoso": "Bom dia, jovem. Como posso ajudá-lo hoje?",
                "robô": "EU SOU UM ROBÔ. EXECUTANDO PROTOCOLO DE COMUNICAÇÃO.",
                "animado": "Olá! Estou super animado para conversar com você!",
                "calmo": "Olá... Que bom que você está aqui... Vamos conversar tranquilamente..."
            }
            
            self.tts.say(test_texts.get(profile_name, "Testando novo perfil de voz."))
            print("Perfil '%s' aplicado com sucesso!" % profile_name)
        else:
            print("Perfil '%s' não encontrado!" % profile_name)
    
    def interactive_voice_config(self):
        """
        Menu interativo para configurar voz
        """
        while True:
            print("\n" + "="*50)
            print("         CONFIGURADOR DE VOZ NAO")
            print("="*50)
            print("1. Listar vozes disponíveis")
            print("2. Listar idiomas disponíveis") 
            print("3. Configurar parâmetros manualmente")
            print("4. Testar variações de voz")
            print("5. Aplicar perfil de voz")
            print("6. Configurar idioma e voz")
            print("7. Selecionar uma voz específica") # Nova opção
            print("0. Sair")
            print("="*50)
            
            try:
                choice = raw_input("Escolha uma opção (0-7): ").strip()
                
                if choice == "0":
                    print("Saindo...")
                    break
                elif choice == "1":
                    self.list_available_voices()
                elif choice == "2":
                    self.list_available_languages()
                elif choice == "3":
                    self.manual_config()
                elif choice == "4":
                    self.test_voice_variations()
                elif choice == "5":
                    self.select_voice_profile()
                elif choice == "6":
                    self.config_language_voice()
                elif choice == "7":
                    self.select_and_set_voice()
                else:
                    print("Opção inválida!")
                    
                raw_input("\nPressione Enter para continuar...")
                
            except KeyboardInterrupt:
                print("\nSaindo...")
                break
            except Exception as e:
                print("Erro:", str(e))
    
    def manual_config(self):
        """
        Configuração manual de parâmetros
        """
        try:
            print("\n=== CONFIGURAÇÃO MANUAL ===")
            speed = int(raw_input("Velocidade (0-100, padrão 50): ") or "50")
            pitch = int(raw_input("Tom (0-100, padrão 50): ") or "50") 
            volume = int(raw_input("Volume (0-100, padrão 80): ") or "80")
            
            self.set_voice_parameters(speed=speed, pitch=pitch, volume=volume)
            
            test = raw_input("Testar configuração? (s/n): ").lower()
            if test == 's':
                self.tts.say("Esta é minha nova configuração de voz. Como está soando?")
                
        except ValueError:
            print("Valores inválidos! Use apenas números.")
        except Exception as e:
            print("Erro:", str(e))
    
    def select_voice_profile(self):
        """
        Seleção de perfil de voz
        """
        profiles = self.create_voice_profiles()
        print("\nEscolha um perfil:")
        for i, name in enumerate(profiles.keys(), 1):
            print("%d. %s" % (i, name.upper()))
        
        try:
            choice = int(raw_input("Número do perfil: ")) - 1
            profile_name = list(profiles.keys())[choice]
            self.apply_voice_profile(profile_name)
        except (ValueError, IndexError):
            print("Seleção inválida!")
    
    def config_language_voice(self):
        """
        Configuração de idioma e voz
        """
        try:
            print("\n=== CONFIGURAÇÃO DE IDIOMA ===")
            lang = raw_input("Idioma (ex: Portuguese, English): ") or "Portuguese"
            preference = raw_input("Preferência (male/female): ") or "female"
            
            self.set_language_and_voice(lang, preference)
            
        except Exception as e:
            print("Erro:", str(e))

    def select_and_set_voice(self):
        """
        Permite ao usuário selecionar e definir uma voz específica da lista de vozes disponíveis.
        """
        print("\n=== SELECIONAR VOZ ===")
        voices = self.list_available_voices()
        
        if not voices:
            print("Nenhuma voz disponível para seleção.")
            return

        try:
            choice = int(raw_input("\nDigite o número da voz que deseja selecionar: ")) - 1
            if 0 <= choice < len(voices):
                selected_voice = voices[choice]
                self.tts.setVoice(selected_voice)
                print("Voz '%s' selecionada com sucesso!" % selected_voice)
                test_text = "Olá! Esta é a voz que você selecionou."
                self.tts.say(test_text)
            else:
                print("Seleção inválida! O número não corresponde a uma voz na lista.")
                
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")


def main():
    """
    Função principal para testar configurações de voz
    """
    NAO_IP = "172.16.60.66"  # Altere para seu IP
    NAO_PORT = 9559
    
    print("=== CONFIGURADOR DE VOZ NAO ===")
    print("Conectando em %s:%d..." % (NAO_IP, NAO_PORT))
    
    voice_config = NAOVoiceConfig(NAO_IP, NAO_PORT)
    
    # Menu interativo
    voice_config.interactive_voice_config()


if __name__ == "__main__":
    main()