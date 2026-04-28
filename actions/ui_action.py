class UIAction:

    def __init__(self, page, context):
        self.page = page
        self.ctx = context

    async def open(self, url):
        base_url = self.ctx.env.get("base_url", "").rstrip("/")

        # 1. url为空 → 直接打开首页
        if not url:
            final_url = base_url

        # 2. 绝对路径（http/https）
        elif url.startswith("http"):
            final_url = url

        # 3. 相对路径
        else:
            final_url = f"{base_url}/{url.lstrip('/')}"

        print(f"[DEBUG] goto: {final_url}")

        await self.page.goto(final_url, wait_until="networkidle")


    async def click(self, locator):
        await self.page.locator(locator).click()

    async def input(self, locator, value):
        await self.page.locator(locator).fill(value)