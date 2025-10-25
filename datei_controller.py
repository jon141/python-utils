import json

class DateiController:
    def __init__(self):
        pass
    
    @staticmethod
    def read_json(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = json.load(file)  # config daten laden
                return content
        except FileNotFoundError:
            print(f'"{file_path}" not found.')
            return None
    
    @staticmethod
    def save_json(file_path, content):
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(content, f, ensure_ascii=False, indent=4)
            return True
        except Exception as e:
            print(f'Error saving to "{file_path}": {e}')
            return False

    @staticmethod
    def read_text(file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                return content
        except FileNotFoundError:
            print(f'"{file_path}" not found.')
            return None
    
    @staticmethod
    def save_text(file_path, content):
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f'Error saving to "{file_path}": {e}')
            return False
    
    @staticmethod
    def append_text(file_path, content):
        try:
            with open(file_path, 'a', encoding='utf-8') as f:
                f.write(content)
            return True
        except Exception as e:
            print(f'Error appending to "{file_path}": {e}')
            return False
