class AssertAction:

    def __init__(self, page):
        self.page = page

    async def assert_text(self, locator, expect):
        text = await self.page.locator(locator).inner_text()
        assert expect in text