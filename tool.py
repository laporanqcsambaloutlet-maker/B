# Author: Le Thien Khoi
# Original Repository: https://github.com/khoilekim3-a11y/Zefame-boost
# Copyright (c) 2025
# This source code is proprietary and confidential.
# Unauthorized copying, redistribution, or selling is prohibited.
# =========================================================

import requests
import time
import uuid
import random
import os
import re
import sys
import math
import platform
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from colorama import init, Fore, Style
import threading
from queue import Queue

init(autoreset=True)

def clear_screen():
    
    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

clear_screen()

class EnhancedRenderer:
    
    
    @staticmethod
    def rainbow_text(text, speed=1):
        
        colors = [
            (255, 0, 0),    # Đỏ
            (255, 165, 0),  # Cam
            (255, 255, 0),  # Vàng
            (0, 255, 0),    # Xanh lá
            (0, 191, 255),  # Xanh dương
            (138, 43, 226), # Tím
            (255, 20, 147)  # Hồng
        ]
        result = []
        offset = int(time.time() * speed) % len(colors)
        for i, char in enumerate(text):
            r, g, b = colors[(i + offset) % len(colors)]
            result.append(f"\033[38;2;{r};{g};{b}m{char}")
        return ''.join(result) + Style.RESET_ALL
    
    @staticmethod
    def gradient_text(text, start_color, end_color):
    
        if len(text) == 0:
            return ""
        
        sr, sg, sb = start_color
        er, eg, eb = end_color
        
        result = []
        for i, char in enumerate(text):
            ratio = i / max(1, len(text) - 1)
            r = int(sr + (er - sr) * ratio)
            g = int(sg + (eg - sg) * ratio)
            b = int(sb + (eb - sb) * ratio)
            result.append(f"\033[38;2;{r};{g};{b}m{char}")
        return ''.join(result) + Style.RESET_ALL
    
    @staticmethod
    def pulse_text(text, base_color=(255, 255, 255), pulse_speed=2):
        
        intensity = (math.sin(time.time() * pulse_speed) + 1) / 2
        r = int(base_color[0] * intensity)
        g = int(base_color[1] * intensity)
        b = int(base_color[2] * intensity)
        return f"\033[38;2;{r};{g};{b}m{text}" + Style.RESET_ALL
    
    @staticmethod
    def chromatic_sequence(text):
        
        colors = [
            (255, 0, 255), (220, 20, 60), (255, 69, 0),
            (255, 140, 0), (255, 215, 0), (173, 255, 47),
            (0, 255, 0), (64, 224, 208), (30, 144, 255),
            (138, 43, 226)
        ]
        result = []
        for i, char in enumerate(text):
            r, g, b = colors[i % len(colors)]
            result.append(f"\033[38;2;{r};{g};{b}m{char}")
        return ''.join(result) + Style.RESET_ALL
    
    @staticmethod
    def chromatic_vertical(text_lines):
        
        colors = [
            (255, 105, 180), (255, 0, 255), (186, 85, 211),
            (138, 43, 226), (75, 0, 130), (0, 0, 255),
            (0, 191, 255), (0, 255, 255), (0, 255, 127)
        ]
        result = []
        for i, line in enumerate(text_lines):
            r, g, b = colors[i % len(colors)]
            result.append(f"\033[38;2;{r};{g};{b}m{line}")
        return '\n'.join(result) + Style.RESET_ALL

class AdvancedCanvas:
   
    
    def __init__(self):
        self.width = self.get_terminal_width()
        self.renderer = EnhancedRenderer()
        
    def get_terminal_width(self):
        
        try:
            if platform.system() == "Windows":
                import ctypes
                from ctypes import wintypes
                handle = ctypes.windll.kernel32.GetStdHandle(-11)
                csbi = wintypes._CONSOLE_SCREEN_BUFFER_INFO()
                ctypes.windll.kernel32.GetConsoleScreenBufferInfo(handle, ctypes.byref(csbi))
                return csbi.srWindow.Right - csbi.srWindow.Left + 1
            else:
                import fcntl
                import termios
                import struct
                try:
                    fd = sys.stdout.fileno()
                    cr = struct.unpack('hh', fcntl.ioctl(fd, termios.TIOCGWINSZ, '1234'))
                    return cr[1]
                except:
                    return 80
        except:
            return 80
    
    def draw_ascii_art(self):
        
        banner = f"""
⠀⠀⠀⠀⢨⠊⠀⢀⢀⠀⠀⠀⠈⠺⡵⡱⠀⠀⠀⢠⠃⠀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡘⢰⡁⠉⠊⠙⢎⣆⠀⠀⠀⠀⢩⢀⠜⠀⠀⠀
⠀⠀⠀⢠⠃⠀⠀⢸⢸⡀⠀⠀⠀⠀⠘⢷⡡⠀⠀⠎⠀⢰⣧⠀⠀⠈⡆⠀⠀⠀⠀⠀⠀⠀⠈⣐⢤⣀⣀⢙⠦⠀⠀⠀⠀⡇⠀⠀⠀⠀
⠀⠀⢀⠃⠀⠀⠀⡌⢸⠃⠀⠀⠀⢀⠀⠀⠑⢧⡸⠀⢀⣿⢻⡀⠀⠀⣻⠀⠀⠀⠀⠀⣠⡴⠛⠉⠀⠀⠀⠑⢝⣦⠀⠀⠀⢰⠠⠁⠀⠀
⠀⠀⠌⠀⠀⠀⡘⣖⣄⢃⠀⠀⠀⠈⢦⡀⠀⡜⡇⠀⣼⠃⠈⢷⣶⢿⠟⠀⠀⠀⢠⠞⠁⠀⣀⠄⠂⣶⣶⣦⠆⠋⠓⠀⢀⣀⡇⠀⠀⠀
⠡⡀⡇⠀⢰⣧⢱⠊⠘⡈⠄⠀⠀⡀⠘⣿⢦⣡⢡⢰⡇⢀⠤⠊⡡⠃⠀⠀⢀⡴⠁⢀⠔⠊⠀⠀⢠⣿⠟⠁⠀⢀⠀⢀⠾⣤⣀⠀⠀⡠
⡀⠱⡇⠀⡆⢃⠀⠀⠀⠃⠀⠀⠀⣧⣀⣹⡄⠙⡾⡏⠀⡌⣠⡾⠁⠀⠀⣠⠊⢠⠔⠁⠀⠀⠀⠀⣸⡏⠀⠀⠀⢨⣪⡄⢻⣥⠫⡳⢊⣴
⠀⠀⢡⢠⠀⢸⡆⠀⣀⠀⠀⠀⠀⠈⣛⢛⣁⣀⠘⣧⣀⢱⡿⠀⠀⢀⡔⢁⢔⠕⠉⠐⣄⣠⠤⠶⠛⠁⢀⣀⠀⠀⠉⠁⠈⠷⣞⠔⡕⣿
⢄⡀⠘⢸⠀⣘⠇⠀⠀⠀⠀⠀⠀⠀⠀⠉⠐⠤⡑⢎⡉⢨⠁⠀⣠⢏⠔⠁⠘⣤⠴⢊⣡⣤⠴⠖⠒⠻⠧⣐⠓⠀⠀⠀⠀⠈⠀⡜⠀⠇
⠤⡈⠑⠇⠡⣻⢠⠊⠉⠉⠉⠑⠒⠤⣀⠀⠀⠀⠈⣾⣄⢘⣫⣜⠮⢿⣆⡴⢊⢥⡪⠛⠉⠀⠀⠀⠀⢀⠄⠂⠁⠀⠀⠀⠀⠀⠀⢧⡀⠈
⠁⠈⠑⠼⣀⣁⣇⠀⣴⡉⠉⠉⠀⠒⡢⠌⣐⡂⠶⣘⢾⡾⠿⢅⠀⣠⣶⡿⠓⠁⢠⠖⣦⡄⠀⠀⠀⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢎⢳
⠀⠀⠀⠀⠉⣇⣿⢜⠙⢷⡄⠀⠀⠀⣄⣠⠼⢶⡛⣡⢴⠀⢀⠛⠱⡀⠀⠀⠀⠀⢀⠎⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡋⠮⡈
⠀⠀⢀⣖⠂⢽⡈⠀⠈⠑⠻⡦⠖⢋⣁⡴⠴⠊⣉⡠⢻⡖⠪⢄⡀⢈⠆⠀⠀⢠⠊⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠤⡵⢤⣃
⠀⠀⠸⢠⡯⣖⢵⡀⠀⠀⣠⣤⠮⠋⠁⠀⠀⠀⠀⠀⠸⣌⢆⢱⡾⠃⢀⠠⠔⠁⣀⢸⠀⠀⠀⠀⠀⡄⠀⠀⠀⠀⠀⠀⠀⡸⠚⡸⠈⠁
⠤⢀⣀⢇⢡⠸⡗⢔⡄⠸⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⡩⠔⢉⡠⠔⠂⠉⢀⠆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⢁⠎⢀⡠⠔
⠀⠀⠀⠘⡌⢦⡃⣎⠘⡄⠀⠀⠀⠀⠀⠀⠀⠀⠠⡟⠠⡐⣋⠤⠀⣀⠤⠐⠂⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡸⢉⠉⠁⠀⠀
⠤⠀⠀⠀⠰⡀⠈⠻⡤⠚⢄⠀⠀⢠⠀⠀⠀⠀⠀⠀⠀⠈⠂⠒⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠃⢸⠀⢀⠤⠊
⣀⠀⠀⠀⠀⠘⠢⡑⢽⡬⢽⢆⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣤⡶⠟⣉⣉⢢⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠇⠀⠈⡖⠓⠒⠂
⠀⢈⣑⣒⡤⠄⠀⠈⠑⠥⣈⠙⠧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⣁⠔⠊⠁⠀⠀⠀⠀⠀⠀⠀⠀⡜⠀⠀⠀⣠⡻⠀⠀⠀⠇⠐⡔⣡
⠉⠉⠁⠀⠒⠒⠒⠒⠀⠤⠤⠍⣒⡗⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡸⠀⠀⢠⡞⢡⠃⠀⠀⠀⢸⠀⠸⣡
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠈⣶⢄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡰⠁⣠⡔⠉⠀⡎⠀⠀⠀⠀⢸⠀⠀⠃
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠇⣀⢼⠀⠀⠀⢉⡄⠈⠐⠤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡀⠀⡜⡡⣾⠃⠀⠀⠸⠀⠀⠀⠀⠀⠀⡧⢄⡈
⠀⠀⠀⠀⠀⠀⠀⣀⠤⠚⠉⠀⡆⠀⠀⠀⠈⡵⢄⡀⠀⠀⠙⠂⠄⣀⡀⠤⠊⠉⢀⣀⣠⡴⢿⣟⠞⠀⠀⢀⠇⠀⠀⠀⠀⠀⠀⡗⠢⢌
⠀⠀⠀⠀⡠⠔⠉⠀⠀⢀⡠⡤⠇⠀⠀⢀⠀⠰⣣⠈⠐⠤⡀⠀⡀⠈⠙⢍⠉⣉⠤⠒⠉⣠⣟⢮⠂⡄⠀⣼⠁⠀⡆⠀⠀⠀⠀⢡⣀⠀
        """
        print(banner)
    
    def render_header(self, title, subtitle=""):
        
        print("\n" + "━" * self.width)
        title_display = self.renderer.gradient_text(f" ✦ {title} ✦ ", (255, 105, 180), (0, 191, 255))
        print(f"{title_display:^{self.width}}")
        if subtitle:
            subtitle_display = self.renderer.gradient_text(subtitle, (255, 215, 0), (50, 205, 50))
            print(f"{subtitle_display:^{self.width}}")
        print("━" * self.width)
    
    def render_progress_bar(self, iteration, total, prefix='', suffix='', length=50, fill='█', color=(0, 255, 0)):
       
        percent = ("{0:.1f}").format(100 * (iteration / float(total)))
        filled_length = int(length * iteration // total)
        bar = fill * filled_length + '░' * (length - filled_length)
        
        gradient_color = (
            int(color[0] * (filled_length / length)),
            int(color[1] * (filled_length / length)),
            int(color[2] * (filled_length / length))
        )
        
        colored_bar = f"\033[38;2;{gradient_color[0]};{gradient_color[1]};{gradient_color[2]}m{bar}\033[0m"
        print(f'\r{prefix} │{colored_bar}│ {percent}% {suffix}', end='', flush=True)
        
        if iteration == total: 
            print()
    
    def render_table(self, headers, data, colors=None):
        
        if not data:
            return
        
        col_widths = [len(str(h)) for h in headers]
        for row in data:
            for i, cell in enumerate(row):
                col_widths[i] = max(col_widths[i], len(str(cell)))
        
        col_widths = [w + 2 for w in col_widths]
        total_width = sum(col_widths) + len(headers) + 1
        
        top_border = "┌" + "─" * (col_widths[0]) + "┬"
        for w in col_widths[1:-1]:
            top_border += "─" * w + "┬"
        top_border += "─" * col_widths[-1] + "┐"
        
        print(self.renderer.gradient_text(top_border, (255, 20, 147), (0, 191, 255)))
        
        header_row = "│"
        for i, header in enumerate(headers):
            header_color = colors[i] if colors and i < len(colors) else (255, 255, 255)
            colored_header = f"\033[38;2;{header_color[0]};{header_color[1]};{header_color[2]}m{header:^{col_widths[i]}}\033[0m"
            header_row += colored_header + "│"
        print(header_row)
        
        mid_border = "├" + "─" * (col_widths[0]) + "┼"
        for w in col_widths[1:-1]:
            mid_border += "─" * w + "┼"
        mid_border += "─" * col_widths[-1] + "┤"
        print(self.renderer.gradient_text(mid_border, (0, 191, 255), (255, 215, 0)))
        
        for row_idx, row in enumerate(data):
            row_str = "│"
            for i, cell in enumerate(row):
                if row_idx % 2 == 0:
                    cell_color = (200, 200, 255) if i % 2 == 0 else (220, 220, 255)
                else:
                    cell_color = (240, 240, 255) if i % 2 == 0 else (255, 240, 240)
                
                colored_cell = f"\033[38;2;{cell_color[0]};{cell_color[1]};{cell_color[2]}m{str(cell):^{col_widths[i]}}\033[0m"
                row_str += colored_cell + "│"
            print(row_str)
        
        bottom_border = "└" + "─" * (col_widths[0]) + "┴"
        for w in col_widths[1:-1]:
            bottom_border += "─" * w + "┴"
        bottom_border += "─" * col_widths[-1] + "┘"
        print(self.renderer.gradient_text(bottom_border, (255, 215, 0), (50, 205, 50)))
    
    def render_card(self, title, content, border_color=(0, 191, 255)):
        
        width = min(60, self.width - 20)
        border = f"\033[38;2;{border_color[0]};{border_color[1]};{border_color[2]}m"
        
        print(f"\n{border}╔{'═' * (width - 2)}╗\033[0m")
        
        title_line = f"{border}║\033[1m {self.renderer.gradient_text(title, (255, 215, 0), border_color):<{width-3}} {border}║\033[0m"
        print(title_line)
        
        print(f"{border}╠{'═' * (width - 2)}╣\033[0m")
        
        if isinstance(content, list):
            for line in content:
                line = str(line)[:width-4]
                print(f"{border}║ \033[0m{line:<{width-3}}{border}║\033[0m")
        else:
            content = str(content)[:width-4]
            print(f"{border}║ \033[0m{content:<{width-3}}{border}║\033[0m")
        
        print(f"{border}╚{'═' * (width - 2)}╝\033[0m")
    
    def animate_text(self, text, animation_type="typing", speed=0.05):
        
        if animation_type == "typing":
            for char in text:
                print(char, end='', flush=True)
                time.sleep(speed)
            print()
        elif animation_type == "fade":
            for i in range(len(text) + 1):
                print(f"\r{text[:i]}", end='', flush=True)
                time.sleep(speed)
            print()
    
    def render_centered(self, text, border_char="═", padding=1):
        
        border = border_char * (self.width - 2)
        print(f"\n{border}╗")
        centered = text.center(self.width - 3)
        print(f"║{centered}║")
        print(f"{border}╝")
    
    def render_panel(self, title, content_lines):
        
        self.render_card(title, content_lines)
    
    def render_service_grid(self, services_data):
        
        headers = ["ID", "Service", "Quantity", "Description", "Status"]
        colors = [
            (0, 255, 0),      # ID
            (255, 255, 255),  # Service
            (255, 215, 0),    # Quantity
            (135, 206, 235),  # Description
            (50, 205, 50)     # Status
        ]
        self.render_table(headers, services_data, colors)
    
    def render_loading(self, message="Loading", duration=2):
        
        frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
        end_time = time.time() + duration
        
        while time.time() < end_time:
            for frame in frames:
                print(f"\r{self.renderer.rainbow_text(frame)} {message}... ", end='', flush=True)
                time.sleep(0.1)
        print(f"\r{' ' * (len(message) + 15)}", end='\r')

class TerminalCanvas:
    
    
    def __init__(self, width=82):
        self.canvas = AdvancedCanvas()
        self.width = width if width else self.canvas.width
        self.renderer = self.canvas.renderer
        
    def render_initialization_display(self):
        
        clear_screen()
        self.canvas.draw_ascii_art()
        
        system_info = [
            f"📅 Date: {datetime.now().strftime('%d/%m/%Y')}",
            f"⏰ Time: {datetime.now().strftime('%H:%M:%S')}",
            f"💻 System: {platform.system()} {platform.release()}",
            f"🐍 Python: {platform.python_version()}",
            f"🚀 Status: Initializing..."
        ]
        
        self.canvas.render_card("📋 SYSTEM INFORMATION", system_info, (0, 191, 255))
    
    def render_service_catalog(self, catalog_entries):
       
        if not catalog_entries:
            error_msg = self.renderer.pulse_text("✗ Service catalog empty.", base_color=(255, 69, 0))
            print(f"\n{error_msg}")
            return
        
        services_by_category = {}
        for entry in catalog_entries:
            category = entry.get('_category', 'other')
            if category not in services_by_category:
                services_by_category[category] = []
            services_by_category[category].append(entry)
        
        for category, entries in services_by_category.items():
            category_title = f"📁 {category.upper()} ({len(entries)} services)"
            self.canvas.animate_text(f"\n{category_title}", "typing", 0.02)
            
            table_data = []
            for service in entries:
                status = "🟢 ACTIVE" if service.get('available') else "🔴 OFFLINE"
                table_data.append([
                    service.get('_display_identifier'),
                    service.get('name', 'N/A'),
                    f"+{service.get('quantity', 'N/A')}",
                    service.get('description', 'N/A')[:30],
                    status
                ])
            
            headers = ["ID", "Service Name", "Quantity", "Description", "Status"]
            header_colors = [
                (0, 255, 0),      # ID - Xanh lá
                (255, 255, 255),  # Tên - Trắng
                (255, 215, 0),    # Số lượng - Vàng
                (135, 206, 235),  # Mô tả - Xanh nhạt
                (50, 205, 50)     # Trạng thái - Xanh lá đậm
            ]
            
            self.canvas.render_table(headers, table_data, header_colors)
    
    def render_execution_dashboard(self, target_url, selected_services, proxy_count):
       
        dashboard_content = [
            "┌─────────────────────────────────────────────────────────────┐",
            "│                     EXECUTION DASHBOARD                     │",
            "├─────────────────────────────────────────────────────────────┤",
            f"│  Target URL:{target_url[:50]:<35} │",
            f"│  Services: {len(selected_services):<3} selected{' ' * 32}│",
            f"│  Proxies: {proxy_count:<3} available{' ' * 32}│",
            f"│  Status: READY{' ' * 41}│",
            "└─────────────────────────────────────────────────────────────┘"
        ]
        
        for line in dashboard_content:
            print(self.renderer.gradient_text(line, (138, 43, 226), (255, 20, 147)))
    
    def render_live_stats(self, metrics):
        
        stats_content = [
            f"Total Attempts: {metrics.get('total_attempts', 0)}",
            f" Successful: {metrics.get('successful', 0)}",
            f" Failed: {metrics.get('failed', 0)}",
            f" Success Rate: {metrics.get('success_rate', 0):.1f}%",
            f" Total Runtime: {metrics.get('runtime', '00:00:00')}",
            f" Current Speed: {metrics.get('speed', 0)} req/min"
        ]
        
        self.canvas.render_card("📈 LIVE STATISTICS", stats_content, (255, 140, 0))
    
    def render_centered(self, text, border_char="═", padding=1):
       
        self.canvas.render_header(text)
    
    def render_panel(self, title, content_lines):
        
        self.canvas.render_card(title, content_lines)

class ProxyManagementSystem:
    
    
    def __init__(self):
        self.proxy_pool = []
        self.current_index = 0
        self.proxy_performance = {}
        self.load_proxy_manifest()
    
    def load_proxy_manifest(self):
        
        manifest_file = "proxy.txt"
        if os.path.exists(manifest_file):
            try:
                with open(manifest_file, 'r', encoding='utf-8') as manifest:
                    entries = [line.strip() for line in manifest if line.strip()]
                    self.proxy_pool = entries
                    for entry in entries:
                        self.proxy_performance[entry] = {'success': 0, 'failure': 0, 'latency': []}
                success_msg = EnhancedRenderer().gradient_text(
                    f"✓ Loaded {len(self.proxy_pool)} proxy configurations",
                    (0, 255, 0),
                    (50, 205, 50)
                )
                print(f"\n{success_msg}")
            except Exception as load_error:
                self.proxy_pool = []
                error_msg = EnhancedRenderer().pulse_text(
                    f"⚠ Proxy manifest load error: {str(load_error)[:50]}",
                    base_color=(255, 69, 0)
                )
                print(f"\n{error_msg}")
        else:
            warning_msg = EnhancedRenderer().gradient_text(
                "⚠ Proxy manifest not found. Operating without proxy.",
                (255, 215, 0),
                (255, 140, 0)
            )
            print(f"\n{warning_msg}")
    
    def acquire_proxy(self):
        
        if not self.proxy_pool:
            return None
        
        selected_proxy = self.proxy_pool[self.current_index]
        self.current_index = (self.current_index + 1) % len(self.proxy_pool)
        return selected_proxy
    
    def record_proxy_performance(self, proxy_address, success=True, latency_ms=0):
        
        if proxy_address in self.proxy_performance:
            if success:
                self.proxy_performance[proxy_address]['success'] += 1
            else:
                self.proxy_performance[proxy_address]['failure'] += 1
            self.proxy_performance[proxy_address]['latency'].append(latency_ms)
            if len(self.proxy_performance[proxy_address]['latency']) > 100:
                self.proxy_performance[proxy_address]['latency'].pop(0)
    
    def purge_failed_proxies(self, threshold=5):
        
        proxies_to_purge = []
        for proxy, metrics in self.proxy_performance.items():
            if metrics['failure'] > threshold and metrics['success'] == 0:
                proxies_to_purge.append(proxy)
        
        for proxy in proxies_to_purge:
            if proxy in self.proxy_pool:
                self.proxy_pool.remove(proxy)
                del self.proxy_performance[proxy]

class NetworkRequestOrchestrator:
   
    
    API_ENDPOINT = "https://zefame-free.com/api_free.php"
    
    def __init__(self, proxy_manager):
        self.proxy_manager = proxy_manager
        self.request_session = requests.Session()
        self.request_history = []
        self.consecutive_failures = 0
        
    def execute_request(self, payload, proxy_utilization=False):
        
        request_configuration = {
            "headers": {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
                "Accept": "application/json, text/plain, */*",
                "Accept-Language": "en-US,en;q=0.9",
                "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
                "Origin": "https://zefame-free.com",
                "Referer": "https://zefame-free.com/",
                "X-Requested-With": "XMLHttpRequest",
            },
            "timeout": 25
        }
        
        if proxy_utilization:
            proxy_address = self.proxy_manager.acquire_proxy()
            if proxy_address:
                request_configuration["proxies"] = {
                    "http": proxy_address,
                    "https": proxy_address
                }
        
        try:
            initiation_time = time.time()
            response = self.request_session.post(
                self.API_ENDPOINT,
                data=payload,
                **request_configuration
            )
            completion_time = time.time()
            
            self.request_history.append({
                'timestamp': datetime.now(),
                'payload': payload,
                'status': response.status_code,
                'latency': completion_time - initiation_time
            })
            
            if len(self.request_history) > 1000:
                self.request_history.pop(0)
            
            if response.status_code == 200:
                return response.json()
            else:
                return {"success": False, "message": f"HTTP {response.status_code}"}
                
        except requests.exceptions.Timeout:
            return {"success": False, "message": "Request timeout exceeded"}
        except requests.exceptions.ConnectionError:
            return {"success": False, "message": "Connection establishment failed"}
        except Exception as request_exception:
            return {"success": False, "message": f"Request exception: {str(request_exception)[:60]}"}
    
    def fetch_service_catalog(self):
        
        catalog_response = self.execute_request({"action": "config"}, proxy_utilization=False)
        if catalog_response and catalog_response.get('success'):
            return catalog_response.get('data', {})
        return {}

class TemporalPatternAnalyzer:
    
    
    def __init__(self):
        self.temporal_patterns = [
            (r'Attendez encore (\d+) minute et (\d+) secondes', 
             lambda match: int(match.group(1)) * 60 + int(match.group(2))),
            (r'attendez (\d+) minutes? et (\d+) secondes?', 
             lambda match: int(match.group(1)) * 60 + int(match.group(2))),
            (r'(\d+)\s*minutes?\s*(\d+)\s*seconds?', 
             lambda match: int(match.group(1)) * 60 + int(match.group(2))),
            (r'(\d+)\s*(?:heures?|h|hours?)', 
             lambda match: int(match.group(1)) * 3600),
            (r'(\d+)\s*minutes?', 
             lambda match: int(match.group(1)) * 60),
            (r'(\d+)\s*seconds?', 
             lambda match: int(match.group(1))),
        ]
    
    def extract_temporal_interval(self, textual_content):
        
        if not textual_content:
            return 0
        
        textual_content = textual_content.lower()
        
        for pattern, converter in self.temporal_patterns:
            pattern_match = re.search(pattern, textual_content, re.IGNORECASE)
            if pattern_match:
                try:
                    return converter(pattern_match)
                except:
                    continue
        
        if any(temporal_indicator in textual_content for temporal_indicator in ['12h', '12 hours', '12 heures']):
            return 43200
        elif any(temporal_indicator in textual_content for temporal_indicator in ['24h', '24 hours', '24 heures']):
            return 86400
        
        return 0
    
    def extract_media_identifier(self, resource_locator):
       
        extraction_patterns = [
            r'/video/(\d+)',
            r'/v/(\d+)',
            r'tiktok\.com/@[^/]+/(\d+)',
            r'tiktok\.com/(?:v|video)/(\d+)'
        ]
        
        for pattern in extraction_patterns:
            pattern_match = re.search(pattern, resource_locator)
            if pattern_match:
                return pattern_match.group(1)
        
        return None

class ServiceCatalogManager:
    
    
    def __init__(self, network_orchestrator):
        self.network_orchestrator = network_orchestrator
        self.catalog_entries = []
        self.catalog_categories = []
        self.last_catalog_update = None
    
    def synchronize_catalog(self):
        
        catalog_data = self.network_orchestrator.fetch_service_catalog()
        
        if catalog_data:
            self.catalog_entries = []
            self.catalog_categories = []
            
            category_priority = ["tiktok", "instagram", "facebook", "youtube", "twitter", "telegram", "other"]
            
            for category in category_priority:
                if category in catalog_data:
                    category_data = catalog_data[category]
                    if isinstance(category_data, dict):
                        service_list = category_data.get('services', [])
                        active_services = [s for s in service_list if s.get('available')]
                        
                        if active_services:
                            self.catalog_categories.append({
                                'name': category,
                                'count': len(active_services)
                            })
                            
                            for service in active_services:
                                service['_category'] = category
                                service['_display_identifier'] = len(self.catalog_entries) + 1
                                self.catalog_entries.append(service)
            
            self.last_catalog_update = datetime.now()
            return True
        
        return False
    
    def retrieve_service_by_display_id(self, display_identifier):
       
        for entry in self.catalog_entries:
            if entry.get('_display_identifier') == display_identifier:
                return entry
        return None
    
    def retrieve_services_by_display_ids(self, display_identifiers):
       
        return [entry for entry in self.catalog_entries 
                if entry.get('_display_identifier') in display_identifiers]

class PerformanceMetricTracker:
    
    def __init__(self):
        self.execution_metrics = {
            'total_execution_attempts': 0,
            'successful_executions': 0,
            'failed_executions': 0,
            'cumulative_wait_duration': 0,
            'initiation_timestamp': None,
            'service_specific_metrics': {}
        }
    
    def record_execution_attempt(self, service_identifier):
       
        self.execution_metrics['total_execution_attempts'] += 1
        
        if service_identifier not in self.execution_metrics['service_specific_metrics']:
            self.execution_metrics['service_specific_metrics'][service_identifier] = {
                'attempts': 0,
                'successes': 0,
                'failures': 0,
                'total_wait': 0
            }
        
        self.execution_metrics['service_specific_metrics'][service_identifier]['attempts'] += 1
    
    def record_execution_success(self, service_identifier, wait_duration):
       
        self.execution_metrics['successful_executions'] += 1
        self.execution_metrics['cumulative_wait_duration'] += wait_duration
        
        if service_identifier in self.execution_metrics['service_specific_metrics']:
            self.execution_metrics['service_specific_metrics'][service_identifier]['successes'] += 1
            self.execution_metrics['service_specific_metrics'][service_identifier]['total_wait'] += wait_duration
    
    def record_execution_failure(self, service_identifier):
        
        self.execution_metrics['failed_executions'] += 1
        
        if service_identifier in self.execution_metrics['service_specific_metrics']:
            self.execution_metrics['service_specific_metrics'][service_identifier]['failures'] += 1
    
    def calculate_success_rate(self):
       
        if self.execution_metrics['total_execution_attempts'] == 0:
            return 0.0
        return (self.execution_metrics['successful_executions'] / 
                self.execution_metrics['total_execution_attempts'] * 100)
    
    def generate_performance_report(self):
        
        if not self.execution_metrics['initiation_timestamp']:
            return []
        
        elapsed = datetime.now() - self.execution_metrics['initiation_timestamp']
        hours = int(elapsed.total_seconds() // 3600)
        minutes = int((elapsed.total_seconds() % 3600) // 60)
        seconds = int(elapsed.total_seconds() % 60)
        
        return [
            f"⏱  Elapsed Time: {hours:02d}:{minutes:02d}:{seconds:02d}",
            f" Total Attempts: {self.execution_metrics['total_execution_attempts']}",
            f" Successful: {self.execution_metrics['successful_executions']}",
            f" Failed: {self.execution_metrics['failed_executions']}",
            f" Success Rate: {self.calculate_success_rate():.1f}%",
            f" Total Wait Duration: {self.execution_metrics['cumulative_wait_duration']//60}m"
        ]

class ContinuousExecutionEngine:
    
    
    def __init__(self, network_orchestrator, catalog_manager, proxy_manager, canvas):
        self.network_orchestrator = network_orchestrator
        self.catalog_manager = catalog_manager
        self.proxy_manager = proxy_manager
        self.canvas = canvas
        self.temporal_analyzer = TemporalPatternAnalyzer()
        self.metric_tracker = PerformanceMetricTracker()
        
        self.service_execution_states = {}
        self.execution_queue = Queue()
        self.execution_metrics = {
            'total_attempts': 0,
            'successful': 0,
            'failed': 0,
            'start_time': None,
            'success_rate': 0.0
        }
    
    def initialize_service_state(self, service_identifier):
        
        if service_identifier not in self.service_execution_states:
            self.service_execution_states[service_identifier] = {
                'next_available_timestamp': 0,
                'proxy_utilization': False,
                'consecutive_failure_count': 0,
                'execution_count': 0,
                'previous_result': None,
                'cooldown_multiplier': 1.0,
                'last_execution_timestamp': 0
            }
    
    def evaluate_service_eligibility(self, service_identifier):
        """Đánh giá tính đủ điều kiện của dịch vụ"""
        self.initialize_service_state(service_identifier)
        execution_state = self.service_execution_states[service_identifier]
        
        current_timestamp = time.time()
        if current_timestamp < execution_state['next_available_timestamp']:
            return False, execution_state['next_available_timestamp'] - current_timestamp
        
        return True, 0
    
    def execute_service_operation(self, service_entry, target_resource):
       
        service_identifier = service_entry.get('id')
        service_designation = service_entry.get('name', 'Unidentified Service')
        display_identifier = service_entry.get('_display_identifier', 0)
        
        self.initialize_service_state(service_identifier)
        execution_state = self.service_execution_states[service_identifier]
        
        is_eligible, wait_duration = self.evaluate_service_eligibility(service_identifier)
        if not is_eligible:
            return {'status': 'cooldown_period', 'wait_duration': wait_duration}
        
        self.metric_tracker.record_execution_attempt(service_identifier)
        
        media_identifier = None
        if "tiktok" in service_designation.lower():
            media_identifier = self.temporal_analyzer.extract_media_identifier(target_resource)
        
        request_payload = {
            "action": "order",
            "service": service_identifier,
            "link": target_resource,
            "uuid": str(uuid.uuid4())
        }
        
        if media_identifier:
            request_payload["videoId"] = media_identifier
        
        proxy_utilization = execution_state['proxy_utilization']
        
        operation_response = self.network_orchestrator.execute_request(
            request_payload, 
            proxy_utilization=proxy_utilization
        )
        
        if not operation_response:
            execution_state['consecutive_failure_count'] += 1
            execution_state['previous_result'] = 'network_anomaly'
            self.metric_tracker.record_execution_failure(service_identifier)
            return {'status': 'execution_error', 'message': 'Network communication failure'}
        
        if operation_response.get('success'):
            execution_state['consecutive_failure_count'] = 0
            execution_state['execution_count'] += 1
            execution_state['previous_result'] = 'execution_successful'
            self.metric_tracker.record_execution_success(service_identifier, 0)
            
            response_data = operation_response.get('data', {})
            wait_interval = 0
            
            next_available = response_data.get('nextAvailable')
            if next_available:
                try:
                    wait_interval = max(10, int(float(next_available) - time.time()))
                except:
                    wait_interval = 60
            
            if wait_interval <= 0:
                temporal_wait = response_data.get('time_wait')
                if temporal_wait:
                    try:
                        wait_interval = int(temporal_wait)
                    except:
                        wait_interval = 60
            
            execution_state['next_available_timestamp'] = time.time() + wait_interval
            self.metric_tracker.record_execution_success(service_identifier, wait_interval)
            
            return {
                'status': 'execution_successful',
                'wait_interval': wait_interval,
                'quantity': service_entry.get('quantity', 'N/A'),
                'response_data': response_data
            }
        else:
            response_message = operation_response.get('message', 'Unspecified error condition')
            wait_interval = self.temporal_analyzer.extract_temporal_interval(response_message)
            
            execution_state['consecutive_failure_count'] += 1
            execution_state['previous_result'] = 'execution_failed'
            self.metric_tracker.record_execution_failure(service_identifier)
            
            if wait_interval > 0:
                adjusted_wait = wait_interval * execution_state['cooldown_multiplier']
                execution_state['next_available_timestamp'] = time.time() + adjusted_wait
                
                if wait_interval > 1200:
                    execution_state['cooldown_multiplier'] = min(3.0, execution_state['cooldown_multiplier'] * 1.2)
                    
                    if self.proxy_manager.proxy_pool:
                        execution_state['proxy_utilization'] = True
            
            return {
                'status': 'execution_failed',
                'message': response_message,
                'wait_interval': wait_interval
            }
    
    def initiate_continuous_execution(self, target_resource, service_identifiers):
        
        if not self.metric_tracker.execution_metrics['initiation_timestamp']:
            self.metric_tracker.execution_metrics['initiation_timestamp'] = datetime.now()
        
        service_entries = self.catalog_manager.retrieve_services_by_display_ids(service_identifiers)
        
        if not service_entries:
            error_msg = EnhancedRenderer().pulse_text("✗ No valid service entries identified", base_color=(255, 69, 0))
            print(f"\n{error_msg}")
            return
        
        self.execution_metrics['start_time'] = datetime.now()
        cycle_counter = 1
        
        try:
            while True:
                eligible_services = []
                
                for service_entry in service_entries:
                    service_identifier = service_entry.get('id')
                    is_eligible, wait_duration = self.evaluate_service_eligibility(service_identifier)
                    
                    if is_eligible:
                        eligible_services.append(service_entry)
                
                if not eligible_services:
                    minimum_wait = float('inf')
                    for service_entry in service_entries:
                        service_identifier = service_entry.get('id')
                        is_eligible, wait_duration = self.evaluate_service_eligibility(service_identifier)
                        if wait_duration < minimum_wait:
                            minimum_wait = wait_duration
                    
                    if minimum_wait < float('inf'):
                        self._render_temporal_countdown(int(minimum_wait), " Awaiting service availability", (255, 140, 0))
                    continue
                
                self.canvas.canvas.render_header(f"CYCLE {cycle_counter}", "Continuous Execution")
                
                execution_results = []
                with ThreadPoolExecutor(max_workers=2) as executor:
                    future_to_service = {
                        executor.submit(self.execute_service_operation, service, target_resource): service 
                        for service in eligible_services[:4]
                    }
                    
                    for future in as_completed(future_to_service):
                        service_entry = future_to_service[future]
                        try:
                            execution_result = future.result(timeout=35)
                            execution_results.append((service_entry, execution_result))
                        except Exception as execution_exception:
                            execution_results.append((service_entry, {
                                'status': 'execution_error', 
                                'message': str(execution_exception)
                            }))
                
                for service_entry, execution_result in execution_results:
                    self._render_execution_result(service_entry, execution_result)
                
                if self.metric_tracker.execution_metrics['total_execution_attempts'] % 5 == 0:
                    self._render_performance_metrics()
                
                cycle_counter += 1
                time.sleep(3)
                
        except KeyboardInterrupt:
            self._render_final_metrics()
    
    def _render_temporal_countdown(self, seconds, prefix="⏳", chromatic_values=(64, 224, 208)):
        
        if seconds <= 0:
            return
        
        initiation_time = time.time()
        termination_time = initiation_time + seconds
        
        while time.time() < termination_time:
            remaining_duration = int(termination_time - time.time())
            temporal_hours = remaining_duration // 3600
            temporal_minutes = (remaining_duration % 3600) // 60
            temporal_seconds = remaining_duration % 60
            
            if temporal_hours > 0:
                temporal_display = f"{temporal_hours:02d}:{temporal_minutes:02d}:{temporal_seconds:02d}"
            else:
                temporal_display = f"{temporal_minutes:02d}:{temporal_seconds:02d}"
            
            r_val, g_val, b_val = chromatic_values
            print(f"\r\033[38;2;{r_val};{g_val};{b_val}m{prefix} {temporal_display}", end='', flush=True)
            time.sleep(1)
        
        print(f"\r{' ' * 60}", end='')
        print(f"\r{prefix} Temporal interval completed")
    
    def _render_execution_result(self, service_entry, execution_result):
        
        service_designation = service_entry.get('name', 'Unidentified Service')
        
        if execution_result['status'] == 'execution_successful':
            success_animation = EnhancedRenderer().rainbow_text("✨", speed=10)
            service_name = EnhancedRenderer().gradient_text(
                service_designation, 
                (0, 255, 0), 
                (50, 205, 50)
            )
            
            wait_minutes = execution_result['wait_interval'] // 60
            wait_seconds = execution_result['wait_interval'] % 60
            
            print(f"{success_animation} {service_name}:")
            print(f"   ✅ Success! +{execution_result.get('quantity', 'N/A')}")
            
            if execution_result['wait_interval'] > 0:
                wait_display = EnhancedRenderer().pulse_text(
                    f"    Cooldown: {wait_minutes}m {wait_seconds}s",
                    base_color=(255, 215, 0)
                )
                print(wait_display)
            
            self.execution_metrics['total_attempts'] += 1
            self.execution_metrics['successful'] += 1
            
        elif execution_result['status'] == 'execution_failed':
            error_icon = EnhancedRenderer().pulse_text("💥", base_color=(255, 0, 0), pulse_speed=3)
            service_name = EnhancedRenderer().gradient_text(
                service_designation, 
                (255, 69, 0), 
                (220, 20, 60)
            )
            
            result_message = execution_result.get('message', 'Unspecified error')
            wait_interval = execution_result.get('wait_interval', 0)
            
            print(f"{error_icon} {service_name}:")
            print(f"   ❌ Error: {result_message[:40]}")
            
            if wait_interval > 1200:
                proxy_warning = EnhancedRenderer().pulse_text(
                    "    Activating proxy rotation...",
                    base_color=(255, 140, 0)
                )
                print(proxy_warning)
            
            self.execution_metrics['total_attempts'] += 1
            self.execution_metrics['failed'] += 1
            
        elif execution_result['status'] == 'cooldown_period':
            wait_minutes = execution_result['wait_duration'] // 60
            wait_seconds = execution_result['wait_duration'] % 60
            info_display = EnhancedRenderer().gradient_text(
                f"⏸ {service_designation}: Cooldown period {wait_minutes}m{wait_seconds}s",
                (135, 206, 250),
                (30, 144, 255)
            )
            print(info_display)
        
       
        if self.execution_metrics['total_attempts'] > 0:
            self.execution_metrics['success_rate'] = (
                self.execution_metrics['successful'] / 
                self.execution_metrics['total_attempts'] * 100
            )
    
    def _render_performance_metrics(self):
        
        if self.metric_tracker.execution_metrics['initiation_timestamp']:
            elapsed = datetime.now() - self.metric_tracker.execution_metrics['initiation_timestamp']
            runtime = str(elapsed).split('.')[0]
            
            stats = {
                'total_attempts': self.execution_metrics['total_attempts'],
                'successful': self.execution_metrics['successful'],
                'failed': self.execution_metrics['failed'],
                'success_rate': self.execution_metrics['success_rate'],
                'runtime': runtime,
                'speed': int(self.execution_metrics['total_attempts'] / max(1, elapsed.total_seconds() / 60))
            }
            
            self.canvas.render_live_stats(stats)
    
    def _render_final_metrics(self):
        
        self._render_performance_metrics()
        print(f"\n{'━' * 80}")
        exit_msg = EnhancedRenderer().gradient_text(
            "🛑 Execution terminated.",
            (0, 191, 255),
            (138, 43, 226)
        )
        print(exit_msg)
        warning_msg = EnhancedRenderer().pulse_text(
            "⚠ Press Ctrl+C again for complete termination.",
            base_color=(255, 215, 0)
        )
        print(warning_msg)

class CentralOrchestrationController:
    
    
    def __init__(self):
        self.canvas = TerminalCanvas(width=82)
        self.proxy_manager = ProxyManagementSystem()
        self.network_orchestrator = NetworkRequestOrchestrator(self.proxy_manager)
        self.catalog_manager = ServiceCatalogManager(self.network_orchestrator)
        self.execution_engine = ContinuousExecutionEngine(
            self.network_orchestrator, 
            self.catalog_manager, 
            self.proxy_manager, 
            self.canvas
        )
        
        self.target_resource = ""
        self.selected_service_identifiers = []
    
    def show_welcome_screen(self):
        
        self.canvas.render_initialization_display()
        
        welcome_messages = [
            "Welcome",
            "Automate your social media growth with precision",
            "Loading advanced modules...",
            "System ready for operation!"
        ]
        
        for msg in welcome_messages:
            self.canvas.canvas.animate_text(f"\n{msg}", "typing", 0.03)
            time.sleep(0.5)
        
        time.sleep(1)
    
    def load_services_with_ui(self):
        
        self.canvas.canvas.render_loading("Fetching service catalog", 3)
        
        if not self.catalog_manager.synchronize_catalog():
            error_msg = self.canvas.canvas.renderer.gradient_text(
                "Failed to load services. Retrying...", 
                (255, 0, 0), 
                (255, 69, 0)
            )
            print(f"\n{error_msg}")
            time.sleep(2)
            
            self.canvas.canvas.render_loading("Retrying connection", 2)
            if not self.catalog_manager.synchronize_catalog():
                critical_error = self.canvas.canvas.renderer.pulse_text(
                    "CRITICAL: Cannot connect to service server!",
                    base_color=(255, 0, 0)
                )
                print(f"\n{critical_error}")
                return False
        
        success_msg = self.canvas.canvas.renderer.gradient_text(
            f"✓ Successfully loaded {len(self.catalog_manager.catalog_entries)} services",
            (0, 255, 0),
            (50, 205, 50)
        )
        print(f"\n{success_msg}")
        return True
    
    def get_user_input_with_style(self):
        
        print("\n" + "━" * self.canvas.width)
        
        url_prompt = self.canvas.canvas.renderer.gradient_text(
            " Enter target URL (TikTok/Instagram/Facebook/...): ",
            (255, 105, 180),
            (0, 191, 255)
        )
        
        print(url_prompt, end='')
        self.target_resource = input().strip()
        
        while not self.target_resource:
            error_prompt = self.canvas.canvas.renderer.pulse_text(
                "URL cannot be empty! Please enter a valid URL: ",
                base_color=(255, 69, 0)
            )
            print(error_prompt, end='')
            self.target_resource = input().strip()
        
        print("\n")
        self.canvas.canvas.render_card(
            " SERVICE SELECTION", 
            "Enter service IDs separated by commas, or type 'all' for all services",
            (255, 215, 0)
        )
        
        selection_prompt = self.canvas.canvas.renderer.gradient_text(
            " Your selection: ",
            (0, 255, 127),
            (64, 224, 208)
        )
        
        print(f"\n{selection_prompt}", end='')
        selection_input = input().strip().lower()
        
        if selection_input == 'all':
            self.selected_service_identifiers = [
                entry.get('_display_identifier') 
                for entry in self.catalog_manager.catalog_entries
            ]
        else:
            try:
                self.selected_service_identifiers = [
                    int(value.strip()) 
                    for value in selection_input.split(',') 
                    if value.strip().isdigit()
                ]
            except:
                self.selected_service_identifiers = []
        
        valid_services = []
        for sid in self.selected_service_identifiers:
            if self.catalog_manager.retrieve_service_by_display_id(sid):
                valid_services.append(sid)
        
        self.selected_service_identifiers = valid_services
        
        if not self.selected_service_identifiers:
            no_services_msg = self.canvas.canvas.renderer.pulse_text(
                "❌ No valid services selected! Exiting...",
                base_color=(255, 0, 0)
            )
            print(f"\n{no_services_msg}")
            return False
        
        return True
    
    def show_execution_summary(self):
       
        summary_content = [
            f" Target: {self.target_resource[:50]}...",
            f" Services Selected: {len(self.selected_service_identifiers)}",
            f" Proxy Pool: {len(self.proxy_manager.proxy_pool)} available",
            f" Ready to launch!"
        ]
        
        self.canvas.canvas.render_card(
            " EXECUTION SUMMARY", 
            summary_content,
            (138, 43, 226)
        )
        
        print("\n" + self.canvas.canvas.renderer.rainbow_text("Starting in:"))
        for i in range(3, 0, -1):
            countdown_text = self.canvas.canvas.renderer.pulse_text(
                f"   {i}...",
                base_color=(255, 69, 0),
                pulse_speed=5
            )
            print(f"\r{countdown_text}", end='', flush=True)
            time.sleep(1)
        
        launch_text = self.canvas.canvas.renderer.rainbow_text("\n\n🔥 LAUNCHING 🔥", speed=10)
        print(launch_text)
        time.sleep(1)
    
    def orchestrate_execution(self):
       
        try:
            self.show_welcome_screen()
            
            if not self.load_services_with_ui():
                return
            
            self.canvas.render_service_catalog(self.catalog_manager.catalog_entries)
            
            if not self.get_user_input_with_style():
                return
            
            self.show_execution_summary()
            
            self.canvas.render_execution_dashboard(
                self.target_resource,
                self.selected_service_identifiers,
                len(self.proxy_manager.proxy_pool)
            )
            
            self.execution_engine.initiate_continuous_execution(
                self.target_resource, 
                self.selected_service_identifiers
            )
            
        except KeyboardInterrupt:
            graceful_exit = self.canvas.canvas.renderer.gradient_text(
                "\n\n✨Shutting down...",
                (255, 20, 147),
                (0, 191, 255)
            )
            print(graceful_exit)
            
        except Exception as e:
            error_display = self.canvas.canvas.renderer.pulse_text(
                f"\nError: {str(e)[:100]}",
                base_color=(255, 0, 0)
            )
            print(error_display)

if __name__ == "__main__":
    try:
        controller = CentralOrchestrationController()
        controller.orchestrate_execution()
        
    except KeyboardInterrupt:
        exit_msg = EnhancedRenderer().gradient_text(
            "\n\n👋 Thank you for using Zeon Automation System!",
            (255, 20, 147),
            (0, 191, 255)
        )
        print(exit_msg)
        
    except Exception as critical_error:
        error_display = """
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║   An unexpected error has occurred. Please check your connection     ║
║   and try again. If the problem persists, contact support.           ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
        """
        print(EnhancedRenderer().rainbow_text(error_display, speed=5))
        print(f"\nError details: {str(critical_error)[:100]}")
