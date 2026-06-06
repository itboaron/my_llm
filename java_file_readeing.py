class CodeIngestor:
    def __init__(self, file_path):
        self.file_path = file_path
        self.raw_content = ""
        self.cleaned_content = ""
    def read_java_file(self):
        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                self.raw_content = file.read()
        except FileNotFoundError:
            return "not found"
        except Exception as e:
            return  "eror"

    def clean_java_code(self):
        cleaned_content = re.split(r'([,.:;?_!"()\']|--|\s)', self.raw_content)
        cleaned_content = [item.strip() for item in cleaned_content if item.strip()]
        return cleaned_content
