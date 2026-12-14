
import inngest
from  fastapi import FastAPI
import inngest.fast_api


from app.inngest_client import inngest_client
from app.workflows import functions


app = FastAPI(
    title="AI Agent Durable Workflows"
)


@app.get("/health")
async def health():
    return {
        "status":'ok'
    }
    
@app.post("/events/hello/")
async def send_hello_event():
    event_ids=await inngest_client.send(
        inngest.Event(
            name = "app/hello.requested",
            data={
                "name":"mohsen"
            }
        )
    )
    
    return {
        "success": True,
        "event_ids": event_ids,
    }
    
inngest.fast_api.serve(
    app,
    inngest_client,
    functions
)