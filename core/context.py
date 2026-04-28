import re

class Context:

    def __init__(self, env):
        self.vars = {}
        self.env = env

    def set(self, key, value):
        self.vars[key] = value

    def resolve(self, value):
        import re

        if not isinstance(value, str):
            return value

        # 👉 如果没有变量表达式，直接返回
        if "${" not in value:
            return value

        matches = re.findall(r"\$\{(.*?)\}", value)

        for m in matches:
            keys = m.split(".")

            data = self.vars if keys[0] in self.vars else self.env

            try:
                for k in keys:
                    data = data[k]
            except Exception:
                data = ""

            value = value.replace(f"${{{m}}}", str(data))

        return value