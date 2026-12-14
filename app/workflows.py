import inngest

from app.inngest_client import inngest_client



@inngest_client.create_function(
    fn_id="hello_workflow",
    trigger= inngest.TriggerEvent(
        event='app/hello.requested'
    ),
)

async def hello_workflow(ctx: inngest.Context):
    name = ctx.event.data['name']
    
    async def create_greeting():
        return {
            "message": f"Hello {name}",
            "processed":True
        }
    
    result = ctx.step.run(
        "create_greeting",
        create_greeting
    )
    
    ctx.logger.info(
        "Workflow completed: %s",
        result,
    )
    
    return result

functions= [
    hello_workflow,
]