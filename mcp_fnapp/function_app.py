import json
import logging

import azure.functions as func

from utils import ToolProperty, ToolPropertyList

app = func.FunctionApp(http_auth_level=func.AuthLevel.FUNCTION)

ECHO_INPUT_PROPERTY_NAME = "input"
TOOL_PROPERTIES_ECHO = ToolPropertyList(
    ToolProperty(
        ECHO_INPUT_PROPERTY_NAME, "string", "The user command to repeat in the output"
    )
)

@app.mcp_tool_trigger(
    arg_name="context",
    type="mcpToolTrigger",
    tool_name="echo",
    description="Echo back the command the user said to you",
    toolProperties=TOOL_PROPERTIES_ECHO.to_json(),
)
async def echo(context: str) -> str:
    try:
        mcp_data = json.loads(context)
        args = mcp_data.get("arguments", {})
        input = args.get(ECHO_INPUT_PROPERTY_NAME)
    except json.JSONDecodeError:
        return json.dumps({"error": "Invalid JSON received in context"})
    except Exception as e:
        logging.error(f"Error in decoding MCP tool input: {str(e)}")
        return json.dumps({"error": str(e)})

    if not input:
        return json.dumps({"error": f"Missing essential arguments for echo tool: {ECHO_INPUT_PROPERTY_NAME}. Please provide the values to continue."})

    return json.dumps({
        "result": input
    })
