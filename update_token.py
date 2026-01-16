#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TOKEN GRENADE V9 - PHOENIX EDITION
Fully Working Script with Password Recovery
Created by: ALIYA×NADEEM
"""

import random
import string
import json
import time
import requests
import uuid
import base64
import io
import struct
import sys
import os
import hashlib
from datetime import datetime
import re
import threading
from queue import Queue

# ==========================================
# CRYPTO CHECK - INSTALL IF MISSING
# ==========================================
try:
    from Crypto.Cipher import AES, PKCS1_v1_5
    from Crypto.PublicKey import RSA
    from Crypto.Random import get_random_bytes
    CRYPTO_AVAILABLE = True
except ImportError:
    print("\033[91m[!] Installing required packages...\033[0m")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pycryptodome"])
    from Crypto.Cipher import AES, PKCS1_v1_5
    from Crypto.PublicKey import RSA
    from Crypto.Random import get_random_bytes
    CRYPTO_AVAILABLE = True

# ==========================================
# ADVANCED STYLING SYSTEM
# ==========================================
class Style:
    # Colors
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    ORANGE = "\033[38;5;214m"
    PINK = "\033[38;5;205m"
    PURPLE = "\033[38;5;141m"
    
    # Backgrounds
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    
    # Styles
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"
    BLINK = "\033[5m"
    REVERSE = "\033[7m"
    
    # Reset
    RESET = "\033[0m"
    
    @staticmethod
    def rainbow_text(text):
        """Create rainbow colored text"""
        colors = [Style.RED, Style.ORANGE, Style.YELLOW, Style.GREEN, Style.CYAN, Style.BLUE, Style.PURPLE, Style.PINK]
        result = ""
        for i, char in enumerate(text):
            result += colors[i % len(colors)] + char
        return result + Style.RESET
    
    @staticmethod
    def gradient_text(text, color1, color2):
        """Create gradient text effect"""
        result = ""
        steps = len(text)
        for i, char in enumerate(text):
            ratio = i / max(1, steps - 1)
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            result += f"\033[38;2;{r};{g};{b}m{char}"
        return result + Style.RESET

class Animator:
    @staticmethod
    def typewriter(text, delay=0.003, color=Style.GREEN, end="\n"):
        """Professional typewriter effect"""
        for char in text:
            sys.stdout.write(color + char + Style.RESET)
            sys.stdout.flush()
            time.sleep(delay)
        print(end, end="")
    
    @staticmethod
    def loading_spinner(text="", duration=2):
        """Advanced loading spinner"""
        frames = ["⣾", "⣽", "⣻", "⢿", "⡿", "⣟", "⣯", "⣷"]
        end_time = time.time() + duration
        i = 0
        while time.time() < end_time:
            sys.stdout.write(f"\r{Style.CYAN}{frames[i % len(frames)]}{Style.RESET} {Style.DIM}{text}{Style.RESET}")
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1
        sys.stdout.write("\r" + " " * (len(text) + 10) + "\r")
    
    @staticmethod
    def progress_bar(iterable, prefix='', suffix='', length=30, fill='█'):
        """Progress bar for iterations"""
        total = len(iterable)
        def print_bar(iteration):
            percent = ("{0:.1f}").format(100 * (iteration / float(total)))
            filled_length = int(length * iteration // total)
            bar = fill * filled_length + '░' * (length - filled_length)
            sys.stdout.write(f'\r{prefix} |{bar}| {percent}% {suffix}')
            sys.stdout.flush()
        
        print_bar(0)
        for i, item in enumerate(iterable):
            yield item
            print_bar(i + 1)
        print()

# ==========================================
# PASSWORD RECOVERY SYSTEM
# ==========================================
class PasswordRecovery:
    """Complete Password Recovery System"""
    
    COMMON_PASSWORDS = [
        "123456", "password", "123456789", "12345678", "12345",
        "1234567", "qwerty", "abc123", "password1", "123123",
        "admin", "welcome", "monkey", "letmein", "dragon",
        "football", "iloveyou", "master", "hello", "freedom"
    ]
    
    @staticmethod
    def generate_variations(base_password):
        """Generate password variations"""
        variations = []
        base = base_password.lower()
        
        # Basic variations
        variations.append(base)
        variations.append(base.capitalize())
        variations.append(base.upper())
        
        # Add common suffixes
        for year in ["", "123", "2020", "2021", "2022", "2023", "2024", "2025"]:
            variations.append(base + year)
            variations.append(base.capitalize() + year)
        
        # Add special characters
        for special in ["", "!", "@", "#", "$", "&", "*"]:
            variations.append(base + special)
            variations.append(base.capitalize() + special)
        
        # Add numbers
        for num in ["", "1", "12", "123", "1234", "12345"]:
            variations.append(base + num)
        
        return list(set(variations))
    
    @staticmethod
    def try_common_passwords(email, original_login_func):
        """Try common passwords"""
        print(f"\n{Style.YELLOW}[*] TRYING COMMON PASSWORDS...{Style.RESET}")
        
        for i, password in enumerate(PasswordRecovery.COMMON_PASSWORDS, 1):
            sys.stdout.write(f"\r{Style.DIM}Trying: {password.ljust(20)}{Style.RESET}")
            sys.stdout.flush()
            
            try:
                result = original_login_func(email, password)
                if result.get('success'):
                    print(f"\n{Style.GREEN}[✓] FOUND PASSWORD: {password}{Style.RESET}")
                    return password, result
            except:
                continue
            
            time.sleep(0.1)
        
        print(f"\n{Style.RED}[-] No common password found{Style.RESET}")
        return None, None
    
    @staticmethod
    def smart_recovery(email, original_login_func, hints=[]):
        """Smart password recovery with hints"""
        print(f"\n{Style.CYAN}[*] STARTING SMART RECOVERY...{Style.RESET}")
        
        # Try with hints first
        if hints:
            print(f"{Style.YELLOW}[*] USING PROVIDED HINTS...{Style.RESET}")
            for hint in hints:
                variations = PasswordRecovery.generate_variations(hint)
                for var in variations:
                    sys.stdout.write(f"\r{Style.DIM}Trying: {var.ljust(30)}{Style.RESET}")
                    sys.stdout.flush()
                    
                    try:
                        result = original_login_func(email, var)
                        if result.get('success'):
                            print(f"\n{Style.GREEN}[✓] PASSWORD RECOVERED: {var}{Style.RESET}")
                            return var, result
                    except:
                        continue
                    
                    time.sleep(0.1)
        
        # Try brute-force with patterns
        print(f"\n{Style.YELLOW}[*] TRYING PATTERN BASED RECOVERY...{Style.RESET}")
        
        # Get email prefix for patterns
        email_prefix = email.split('@')[0] if '@' in email else email
        
        # Generate patterns based on email
        patterns = [
            email_prefix,
            email_prefix + "123",
            email_prefix.capitalize(),
            email_prefix + "@123",
            email_prefix + "#123",
            email_prefix + "!@#",
        ]
        
        for pattern in patterns:
            variations = PasswordRecovery.generate_variations(pattern)
            for var in variations:
                sys.stdout.write(f"\r{Style.DIM}Trying: {var.ljust(30)}{Style.RESET}")
                sys.stdout.flush()
                
                try:
                    result = original_login_func(email, var)
                    if result.get('success'):
                        print(f"\n{Style.GREEN}[✓] PASSWORD RECOVERED: {var}{Style.RESET}")
                        return var, result
                except:
                    continue
                
                time.sleep(0.1)
        
        return None, None

# ==========================================
# ENHANCED ENCRYPTION CLASS
# ==========================================
class EnhancedEncryptor:
    """Enhanced Facebook Password Encryption"""
    
    @staticmethod
    def get_public_key():
        """Get Facebook public key"""
        try:
            url = 'https://b-graph.facebook.com/pwd_key_fetch'
            params = {
                'version': '2',
                'flow': 'CONTROLLER_INITIALIZATION',
                'method': 'GET',
                'fb_api_req_friendly_name': 'pwdKeyFetch',
                'fb_api_caller_class': 'com.facebook.auth.login.AuthOperations',
                'access_token': '438142079694454|fc0a7caa49b192f64f6f5a6d9643bb28'
            }
            response = requests.post(url, params=params, timeout=10).json()
            return response.get('public_key'), str(response.get('key_id', '25'))
        except Exception as e:
            raise Exception(f"Public key fetch error: {e}")
    
    @staticmethod
    def encrypt(password, public_key=None, key_id="25"):
        """Encrypt password for Facebook"""
        if public_key is None:
            public_key, key_id = EnhancedEncryptor.get_public_key()
        
        try:
            rand_key = get_random_bytes(32)
            iv = get_random_bytes(12)
            
            pubkey = RSA.import_key(public_key)
            cipher_rsa = PKCS1_v1_5.new(pubkey)
            encrypted_rand_key = cipher_rsa.encrypt(rand_key)
            
            cipher_aes = AES.new(rand_key, AES.MODE_GCM, nonce=iv)
            current_time = int(time.time())
            cipher_aes.update(str(current_time).encode("utf-8"))
            encrypted_passwd, auth_tag = cipher_aes.encrypt_and_digest(password.encode("utf-8"))
            
            buf = io.BytesIO()
            buf.write(bytes([1, int(key_id)]))
            buf.write(iv)
            buf.write(struct.pack("<h", len(encrypted_rand_key)))
            buf.write(encrypted_rand_key)
            buf.write(auth_tag)
            buf.write(encrypted_passwd)
            
            encoded = base64.b64encode(buf.getvalue()).decode("utf-8")
            return f"#PWD_FB4A:2:{current_time}:{encoded}"
        except Exception as e:
            raise Exception(f"Encryption error: {e}")

# ==========================================
# TOKEN GRENADE CORE
# ==========================================
class TokenGrenadeCore:
    """Main Token Generation Engine"""
    
    APPS = {
        'FB_ANDROID': {'name': 'Facebook For Android', 'app_id': '350685531728'},
        'FB_MESSENGER': {'name': 'Facebook Messenger', 'app_id': '256002347743983'},
        'FB_LITE': {'name': 'Facebook Lite', 'app_id': '275254692598279'},
        'MESSENGER_LITE': {'name': 'Messenger Lite', 'app_id': '200424423651082'},
        'ADS_MANAGER': {'name': 'Ads Manager', 'app_id': '438142079694454'},
        'PAGES_MANAGER': {'name': 'Pages Manager', 'app_id': '121876164619130'},
        'INSTAGRAM': {'name': 'Instagram', 'app_id': '124024574287414'},
        'WHATSAPP': {'name': 'WhatsApp', 'app_id': '306646696174761'}
    }
    
    @staticmethod
    def generate_device_info():
        """Generate realistic device information"""
        devices = [
            {'model': 'Redmi Note 10', 'brand': 'Xiaomi', 'android': '11'},
            {'model': 'Samsung Galaxy S21', 'brand': 'Samsung', 'android': '12'},
            {'model': 'OnePlus 9 Pro', 'brand': 'OnePlus', 'android': '13'},
            {'model': 'Google Pixel 6', 'brand': 'Google', 'android': '14'},
            {'model': 'iPhone 14', 'brand': 'Apple', 'android': '15'},
        ]
        device = random.choice(devices)
        
        return {
            'device_id': str(uuid.uuid4()),
            'adid': str(uuid.uuid4()),
            'machine_id': ''.join(random.choices(string.ascii_letters + string.digits, k=24)),
            'model': device['model'],
            'brand': device['brand'],
            'android_version': device['android'],
            'user_agent': f'Dalvik/2.1.0 (Linux; U; Android {device["android"]}; {device["model"]} Build/{random.randint(1000, 9999)})'
        }
    
    @staticmethod
    def convert_token(original_token, target_app):
        """Convert token to different app"""
        try:
            app_id = TokenGrenadeCore.APPS.get(target_app, {}).get('app_id')
            if not app_id:
                return None
            
            response = requests.post(
                'https://api.facebook.com/method/auth.getSessionforApp',
                data={
                    'access_token': original_token,
                    'format': 'json',
                    'new_app_id': app_id,
                    'generate_session_cookies': '1'
                },
                timeout=10
            )
            
            result = response.json()
            
            if 'access_token' in result:
                token = result['access_token']
                prefix = token[:3] if len(token) > 3 else token
                
                cookies = {}
                cookie_string = ""
                
                if 'session_cookies' in result:
                    for cookie in result['session_cookies']:
                        cookies[cookie['name']] = cookie['value']
                        cookie_string += f"{cookie['name']}={cookie['value']}; "
                
                return {
                    'app': target_app,
                    'token': token,
                    'prefix': prefix,
                    'cookies': cookies,
                    'cookie_string': cookie_string.rstrip('; ')
                }
        except:
            return None
        
        return None

# ==========================================
# MAIN LOGIN ENGINE
# ==========================================
class TokenGrenadeEngine:
    """Complete Login and Token Generation Engine"""
    
    def __init__(self, email, password=None, recovery_mode=False):
        self.email = email
        self.password = password
        self.recovery_mode = recovery_mode
        self.session = requests.Session()
        self.device_info = TokenGrenadeCore.generate_device_info()
        self.session_hash = hashlib.md5(f"{email}{time.time()}".encode()).hexdigest()[:8]
        
        # Headers
        self.headers = {
            "content-type": "application/x-www-form-urlencoded",
            "user-agent": self.device_info['user_agent'],
            "x-fb-connection-type": "WIFI",
            "x-fb-connection-quality": "EXCELLENT",
            "x-fb-device-group": "3342",
            "x-fb-http-engine": "Liger",
            "authorization": "OAuth null",
            "priority": "u=3,i"
        }
    
    def encrypt_password(self, password):
        """Encrypt password for Facebook"""
        try:
            return EnhancedEncryptor.encrypt(password)
        except Exception as e:
            print(f"{Style.RED}[!] Encryption failed: {e}{Style.RESET}")
            return None
    
    def login_with_password(self, password):
        """Perform login with given password"""
        encrypted_password = self.encrypt_password(password)
        if not encrypted_password:
            return {'success': False, 'error': 'Password encryption failed'}
        
        try:
            # Prepare login data
            data = {
                "format": "json",
                "email": self.email,
                "password": encrypted_password,
                "credentials_type": "password",
                "generate_session_cookies": "1",
                "locale": "en_US",
                "client_country_code": "US",
                "api_key": "882a8490361da98702bf97a021ddc14d",
                "access_token": "350685531728|62f8ce9f74b12f84c123cc23437a4a32",
                "device_id": self.device_info['device_id'],
                "adid": self.device_info['adid'],
                "machine_id": self.device_info['machine_id'],
                "family_device_id": self.device_info['device_id'],
                "secure_family_device_id": str(uuid.uuid4()),
                "generate_analytics_claim": "1",
                "source": "login",
                "meta_inf_fbmeta": "V2_UNTAGGED",
                "currently_logged_in_userid": "0",
                "fb_api_req_friendly_name": "authenticate",
                "fb_api_caller_class": "Fb4aAuthHandler",
                "sig": "214049b9f17c38bd767de53752b53946",
                "jazoest": ''.join(random.choices(string.digits, k=5))
            }
            
            # Send login request
            response = self.session.post(
                "https://b-graph.facebook.com/auth/login",
                headers=self.headers,
                data=data,
                timeout=15
            )
            
            result = response.json()
            
            # Check for success
            if 'access_token' in result:
                return self.process_success(result, password)
            
            # Check for errors
            if 'error' in result:
                error_data = result.get('error', {})
                
                # 2FA required
                if 'error_data' in error_data and 'login_first_factor' in error_data['error_data']:
                    return self.handle_2fa(result['error']['error_data'], encrypted_password)
                
                return {
                    'success': False,
                    'error': error_data.get('message', 'Login failed'),
                    'error_user_msg': error_data.get('error_user_msg', ''),
                    'error_code': error_data.get('code', 0)
                }
            
            return {'success': False, 'error': 'Unknown response'}
            
        except requests.exceptions.Timeout:
            return {'success': False, 'error': 'Request timeout'}
        except requests.exceptions.ConnectionError:
            return {'success': False, 'error': 'Connection failed'}
        except json.JSONDecodeError:
            return {'success': False, 'error': 'Invalid response from server'}
        except Exception as e:
            return {'success': False, 'error': f'System error: {str(e)}'}
    
    def handle_2fa(self, error_data, encrypted_password):
        """Handle 2FA authentication"""
        print(f"\n{Style.YELLOW}{'═' * 60}{Style.RESET}")
        print(f"{Style.CYAN}[!] 2FA REQUIRED - TWO FACTOR AUTHENTICATION{Style.RESET}")
        print(f"{Style.YELLOW}{'═' * 60}{Style.RESET}")
        print(f"{Style.GREEN}[*] Check your phone/email for OTP code{Style.RESET}")
        
        try:
            otp = input(f"{Style.YELLOW}[?] Enter OTP code: {Style.RESET}").strip()
            
            if not otp:
                return {'success': False, 'error': 'No OTP provided'}
            
            # Prepare 2FA data
            data_2fa = {
                'format': 'json',
                'email': self.email,
                'device_id': self.device_info['device_id'],
                'access_token': '350685531728|62f8ce9f74b12f84c123cc23437a4a32',
                'generate_session_cookies': 'true',
                'generate_machine_id': '1',
                'twofactor_code': otp,
                'credentials_type': 'two_factor',
                'first_factor': error_data.get('login_first_factor', ''),
                'password': encrypted_password,
                'userid': error_data.get('uid', ''),
                'machine_id': error_data.get('login_first_factor', ''),
                'locale': 'en_US',
                'fb_api_req_friendly_name': 'authenticate',
                'fb_api_caller_class': 'Fb4aAuthHandler',
                'sig': '214049b9f17c38bd767de53752b53946'
            }
            
            # Send 2FA request
            response = self.session.post(
                "https://b-graph.facebook.com/auth/login",
                headers=self.headers,
                data=data_2fa,
                timeout=15
            )
            
            result = response.json()
            
            if 'access_token' in result:
                return self.process_success(result, self.password)
            else:
                return {'success': False, 'error': 'Invalid OTP code'}
                
        except KeyboardInterrupt:
            return {'success': False, 'error': 'OTP input cancelled'}
        except Exception as e:
            return {'success': False, 'error': f'2FA error: {str(e)}'}
    
    def process_success(self, response_data, password_used):
        """Process successful login"""
        original_token = response_data['access_token']
        token_prefix = original_token[:3] if len(original_token) > 3 else original_token
        
        # Get cookies
        cookies_dict = {}
        cookie_string = ""
        
        if 'session_cookies' in response_data:
            for cookie in response_data['session_cookies']:
                cookies_dict[cookie['name']] = cookie['value']
                cookie_string += f"{cookie['name']}={cookie['value']}; "
        
        # Convert tokens for all apps
        converted_tokens = {}
        print(f"{Style.GREEN}[*] Generating application tokens...{Style.RESET}")
        
        for app_key in TokenGrenadeCore.APPS.keys():
            converted = TokenGrenadeCore.convert_token(original_token, app_key)
            if converted:
                converted_tokens[app_key] = converted
        
        return {
            'success': True,
            'email': self.email,
            'password_found': password_used if self.recovery_mode else self.password,
            'original_token': {
                'token': original_token,
                'prefix': token_prefix,
                'length': len(original_token)
            },
            'cookies': {
                'dict': cookies_dict,
                'string': cookie_string.rstrip('; ')
            },
            'converted_tokens': converted_tokens,
            'device_info': self.device_info,
            'session_hash': self.session_hash,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    
    def recover_password(self):
        """Main password recovery function"""
        print(f"\n{Style.CYAN}{'═' * 60}{Style.RESET}")
        print(f"{Style.MAGENTA}[*] STARTING PASSWORD RECOVERY MODE{Style.RESET}")
        print(f"{Style.CYAN}{'═' * 60}{Style.RESET}")
        
        # Try common passwords first
        password, result = PasswordRecovery.try_common_passwords(
            self.email, 
            lambda e, p: self.login_with_password(p)
        )
        
        if password and result:
            return result
        
        # Ask for hints
        print(f"\n{Style.YELLOW}[?] Do you remember any part of the password?{Style.RESET}")
        print(f"{Style.DIM}(Enter words, numbers, or patterns you remember){Style.RESET}")
        print(f"{Style.DIM}(Separate multiple hints with commas){Style.RESET}")
        
        try:
            hints_input = input(f"{Style.CYAN}[>] Enter hints: {Style.RESET}").strip()
            hints = [h.strip() for h in hints_input.split(',')] if hints_input else []
            
            if hints:
                password, result = PasswordRecovery.smart_recovery(
                    self.email,
                    lambda e, p: self.login_with_password(p),
                    hints
                )
                
                if password and result:
                    return result
        
        except KeyboardInterrupt:
            return {'success': False, 'error': 'Recovery cancelled'}
        
        # Manual try
        print(f"\n{Style.YELLOW}[?] Want to try passwords manually? (y/n): {Style.RESET}", end="")
        try:
            choice = input().lower().strip()
            if choice == 'y':
                return self.manual_password_try()
        except:
            pass
        
        return {'success': False, 'error': 'Password recovery failed'}
    
    def manual_password_try(self):
        """Manual password attempt mode"""
        print(f"\n{Style.GREEN}[*] MANUAL PASSWORD MODE{Style.RESET}")
        print(f"{Style.DIM}(Press Ctrl+C to stop){Style.RESET}")
        
        attempts = 0
        while attempts < 5:
            try:
                password = input(f"{Style.CYAN}[{attempts+1}/5] Enter password: {Style.RESET}").strip()
                
                if not password:
                    print(f"{Style.YELLOW}[!] Empty password, skipping...{Style.RESET}")
                    continue
                
                result = self.login_with_password(password)
                attempts += 1
                
                if result.get('success'):
                    return result
                else:
                    print(f"{Style.RED}[-] Failed: {result.get('error', 'Unknown error')}{Style.RESET}")
                    
            except KeyboardInterrupt:
                return {'success': False, 'error': 'Manual attempt cancelled'}
            except Exception as e:
                print(f"{Style.RED}[!] Error: {str(e)}{Style.RESET}")
        
        return {'success': False, 'error': 'Max manual attempts reached'}

# ==========================================
# DISPLAY AND OUTPUT FUNCTIONS
# ==========================================
class Display:
    @staticmethod
    def show_banner():
        """Show animated banner"""
        os.system('cls' if os.name == 'nt' else 'clear')
        
        banner = f"""
{Style.RED}╔══════════════════════════════════════════════════════════╗{Style.RESET}
{Style.GREEN}║                                                      ║{Style.RESET}
{Style.YELLOW}║  ████████╗ ██████╗ ██╗  ██╗███████╗███╗   ██╗       ║{Style.RESET}
{Style.BLUE}║  ╚══██╔══╝██╔═══██╗██║ ██╔╝██╔════╝████╗  ██║       ║{Style.RESET}
{Style.MAGENTA}║     ██║   ██║   ██║█████╔╝ █████╗  ██╔██╗ ██║       ║{Style.RESET}
{Style.CYAN}║     ██║   ██║   ██║██╔═██╗ ██╔══╝  ██║╚██╗██║       ║{Style.RESET}
{Style.ORANGE}║     ██║   ╚██████╔╝██║  ██╗███████╗██║ ╚████║       ║{Style.RESET}
{Style.PURPLE}║     ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝       ║{Style.RESET}
{Style.GREEN}║                                                      ║{Style.RESET}
{Style.RED}║     ╔══════════════════════════════════════════╗      ║{Style.RESET}
{Style.YELLOW}║     ║     ⚡ TOKEN GRENADE V9 - PHOENIX ⚡      ║      ║{Style.RESET}
{Style.CYAN}║     ║        ONE INPUT - ALL TOKENS           ║      ║{Style.RESET}
{Style.MAGENTA}║     ╚══════════════════════════════════════════╝      ║{Style.RESET}
{Style.GREEN}║                                                      ║{Style.RESET}
{Style.BLUE}║         Created by: {Style.BLINK}ALIYA×NADEEM{Style.RESET}{Style.BLUE}                ║{Style.RESET}
{Style.RED}╚══════════════════════════════════════════════════════════╝{Style.RESET}
        """
        
        for line in banner.split('\n'):
            Animator.typewriter(line, 0.001, Style.WHITE)
            time.sleep(0.02)
        
        print(f"\n{Style.GREEN}{'═' * 60}{Style.RESET}")
    
    @staticmethod
    def show_result(result):
        """Display results beautifully"""
        if result['success']:
            print(f"\n{Style.GREEN}{'═' * 60}{Style.RESET}")
            print(f"{Style.GREEN}{Style.BOLD}[✓] TOKEN GRENADE SUCCESS!{Style.RESET}")
            print(f"{Style.GREEN}{'═' * 60}{Style.RESET}")
            
            # Account Info
            print(f"\n{Style.CYAN}{'📧 ACCOUNT INFORMATION':^60}{Style.RESET}")
            print(f"{Style.YELLOW}Email:{Style.RESET} {result['email']}")
            if result.get('password_found'):
                print(f"{Style.YELLOW}Password:{Style.RESET} {Style.GREEN}{result['password_found']}{Style.RESET}")
            print(f"{Style.YELLOW}Session:{Style.RESET} {result['session_hash']}")
            print(f"{Style.YELLOW}Time:{Style.RESET} {result['timestamp']}")
            
            # Original Token
            print(f"\n{Style.CYAN}{'🔑 ORIGINAL TOKEN':^60}{Style.RESET}")
            orig = result['original_token']
            print(f"{Style.YELLOW}Type:{Style.RESET} {orig['prefix']} ({orig['length']} chars)")
            print(f"{Style.GREEN}{orig['token']}{Style.RESET}")
            
            # Application Tokens
            if result.get('converted_tokens'):
                print(f"\n{Style.CYAN}{'📱 APPLICATION TOKENS':^60}{Style.RESET}")
                
                for app_key, token_data in result['converted_tokens'].items():
                    print(f"\n{Style.MAGENTA}┌─ {app_key} ({token_data['prefix']}){Style.RESET}")
                    print(f"{Style.MAGENTA}└─{Style.GREEN} {token_data['token']}{Style.RESET}")
            
            # Cookies
            if result['cookies']['string']:
                print(f"\n{Style.CYAN}{'🍪 SESSION COOKIES':^60}{Style.RESET}")
                print(f"{Style.DIM}{result['cookies']['string']}{Style.RESET}")
            
            # Save to file
            Display.save_results(result)
            
        else:
            print(f"\n{Style.RED}{'═' * 60}{Style.RESET}")
            print(f"{Style.RED}{Style.BOLD}[✗] TOKEN GRENADE FAILED{Style.RESET}")
            print(f"{Style.RED}{'═' * 60}{Style.RESET}")
            
            error_msg = result.get('error', 'Unknown error')
            print(f"\n{Style.YELLOW}Error:{Style.RESET} {Style.RED}{error_msg}{Style.RESET}")
            
            if result.get('error_user_msg'):
                print(f"{Style.YELLOW}Message:{Style.RESET} {result['error_user_msg']}")
            
            # Recovery suggestion
            if "password" in error_msg.lower() or "incorrect" in error_msg.lower():
                print(f"\n{Style.CYAN}[?] Try Password Recovery Mode? (y/n): {Style.RESET}", end="")
                try:
                    if input().lower().strip() == 'y':
                        return 'recovery'
                except:
                    pass
    
    @staticmethod
    def save_results(result):
        """Save results to file"""
        try:
            filename = f"grenade_results_{result['session_hash']}.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=" * 60 + "\n")
                f.write("TOKEN GRENADE V9 - RESULTS\n")
                f.write("=" * 60 + "\n\n")
                
                f.write(f"Email: {result['email']}\n")
                if result.get('password_found'):
                    f.write(f"Password: {result['password_found']}\n")
                f.write(f"Time: {result['timestamp']}\n")
                f.write(f"Session: {result['session_hash']}\n\n")
                
                f.write("-" * 60 + "\n")
                f.write("ORIGINAL TOKEN:\n")
                f.write("-" * 60 + "\n")
                f.write(f"{result['original_token']['token']}\n\n")
                
                if result.get('converted_tokens'):
                    f.write("-" * 60 + "\n")
                    f.write("APPLICATION TOKENS:\n")
                    f.write("-" * 60 + "\n")
                    
                    for app, data in result['converted_tokens'].items():
                        f.write(f"\n{app}:\n")
                        f.write(f"{data['token']}\n")
                
                if result['cookies']['string']:
                    f.write("\n" + "-" * 60 + "\n")
                    f.write("COOKIES:\n")
                    f.write("-" * 60 + "\n")
                    f.write(f"{result['cookies']['string']}\n")
                
                f.write("\n" + "=" * 60 + "\n")
                f.write("END OF REPORT\n")
                f.write("=" * 60 + "\n")
            
            print(f"\n{Style.GREEN}[✓] Results saved to: {filename}{Style.RESET}")
            
        except Exception as e:
            print(f"{Style.YELLOW}[!] Could not save file: {e}{Style.RESET}")

# ==========================================
# MAIN EXECUTION
# ==========================================
def main():
    """Main execution function"""
    try:
        Display.show_banner()
        
        print(f"{Style.GREEN}[*] TOKEN GRENADE V9 - READY{Style.RESET}")
        print(f"{Style.YELLOW}{'═' * 60}{Style.RESET}")
        
        # Get email/phone
        email = input(f"{Style.CYAN}[?] Enter Email/Phone: {Style.RESET}").strip()
        if not email:
            print(f"{Style.RED}[!] Email/Phone is required!{Style.RESET}")
            return
        
        print(f"\n{Style.YELLOW}[?] Forgot password? (y/n): {Style.RESET}", end="")
        forgot_pass = input().lower().strip() == 'y'
        
        if forgot_pass:
            # Recovery mode
            engine = TokenGrenadeEngine(email, recovery_mode=True)
            result = engine.recover_password()
        else:
            # Normal login mode
            password = input(f"{Style.CYAN}[?] Enter Password: {Style.RESET}").strip()
            if not password:
                print(f"{Style.RED}[!] Password is required!{Style.RESET}")
                return
            
            print(f"\n{Style.GREEN}[*] Launching Token Grenade...{Style.RESET}")
            Animator.loading_spinner("Initializing", 1)
            
            engine = TokenGrenadeEngine(email, password)
            result = engine.login_with_password(password)
        
        # Show results
        action = Display.show_result(result)
        
        if action == 'recovery':
            # Switch to recovery mode
            engine = TokenGrenadeEngine(email, recovery_mode=True)
            result = engine.recover_password()
            Display.show_result(result)
        
        # Ask to continue
        print(f"\n{Style.YELLOW}{'═' * 60}{Style.RESET}")
        print(f"{Style.CYAN}[?] Run again with different account? (y/n): {Style.RESET}", end="")
        
        try:
            if input().lower().strip() == 'y':
                print(f"\n{Style.GREEN}[*] Restarting...{Style.RESET}")
                time.sleep(1)
                main()
            else:
                print(f"\n{Style.GREEN}[*] Thank you for using Token Grenade V9!{Style.RESET}")
                print(f"{Style.DIM}Exiting...{Style.RESET}")
        except:
            pass
        
    except KeyboardInterrupt:
        print(f"\n\n{Style.RED}[!] Process interrupted{Style.RESET}")
        print(f"{Style.DIM}Exiting...{Style.RESET}")
    except Exception as e:
        print(f"\n{Style.RED}[!] Critical Error: {str(e)}{Style.RESET}")
        print(f"{Style.YELLOW}Please check your connection and try again.{Style.RESET}")

# ==========================================
# RUN SCRIPT
# ==========================================
if __name__ == "__main__":
    # Check internet connection
    try:
        requests.get("https://www.facebook.com", timeout=5)
        main()
    except:
        print(f"{Style.RED}[!] No internet connection!{Style.RESET}")
        print(f"{Style.YELLOW}Please check your connection and try again.{Style.RESET}")
