from core.parser import CaseParser
from core.executor import StepExecutor

class TestRunner:

    def __init__(self, page, context):
        self.page = page
        self.context = context

    async def run_case(self, case_path):
        case = CaseParser.load_case(case_path)

        executor = StepExecutor(self.page, self.context)

        for step in case["steps"]:
            await executor.execute(step)