import yaml

class CaseParser:

    @staticmethod
    def load_case(path):
        with open(path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)