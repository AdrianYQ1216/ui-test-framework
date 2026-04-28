import pytest
import yaml
import os
from playwright.async_api import async_playwright
from core.runner import TestRunner
from core.context import Context


@pytest.mark.asyncio
async def test_login():

    # 1️加载环境配置
    with open("config/env/prod.yaml", "r", encoding="utf-8") as f:
        env = yaml.safe_load(f)

    context = Context(env)

    # 2️控制是否显示UI（本地调试 / CI）
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"

    async with async_playwright() as p:

        browser = await p.chromium.launch(
            headless=HEADLESS,     #  本地默认开UI
            slow_mo=300 if not HEADLESS else 0  # 调试慢一点
        )

        page = await browser.new_page()

        runner = TestRunner(page, context)

        try:
            # 执行用例
            await runner.run_case("cases/smoke/login.yaml")

        except Exception as e:
            # 出错自动截图（关键）
            os.makedirs("reports", exist_ok=True)
            await page.screenshot(path="reports/error.png")

            print(f"[ERROR] test failed: {e}")
            raise

        finally:
            # 确保资源释放
            await browser.close()