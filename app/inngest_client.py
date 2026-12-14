import logging
import inngest

logger = logging.getLogger("ai_agent_04")

inngest_client = inngest.Inngest(
    app_id="ai_agent_04",
    logger=logger
)