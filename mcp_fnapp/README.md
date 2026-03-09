# MCP Azure Function App

TLDR: I was frustrated that many of the Azure (official) solution accelerator don't work out of the box ... in Q1 2026, more than a year after MCP went viral. Hence, I put together some code that you can deploy to Azure as of Q1 2026 and it will actually work.

I intend to keep it minimal and showcase how to do things rather than exhibit all the complex functionality Azure is capable of.

Fill in the values in `local.settings.json`. Then, you can:
- Run the server with: `cd mcp_fnapp && func host start`
- Deploy it with: `func azure functionapp publish <fn_app_name> --publish-local-settings`
- Inspect it in a UI with: `npx @modelcontextprotocol/inspector`

To use the remote server with authentication, make sure you supply the header `x-functions-key` with value found in Azure as an API key or use OAuth2.0
