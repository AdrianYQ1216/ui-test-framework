from actions.assert_action import AssertAction
from actions.ui_action import UIAction


class StepExecutor:

    def __init__(self, page, context):
        self.ui = UIAction(page, context)
        self.assertion = AssertAction(page)
        self.ctx = context

    async def execute(self, step):
        action = step["action"]

        # 参数解析
        params = {
            k: self.ctx.resolve(v)
            for k, v in step.items() if k != "action"
        }

        if hasattr(self.ui, action):
            return await getattr(self.ui, action)(**params)

        if hasattr(self.assertion, action):
            return await getattr(self.assertion, action)(**params)

        raise Exception(f"Unknown action: {action}")