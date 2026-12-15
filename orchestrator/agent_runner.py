from langsmith import traceable


@traceable(run_type="chain")
async def run_agent(skill_file: str):
    prompt = (
            f"Placeholder prompt for {skill_file}."
    )
    print(prompt);
