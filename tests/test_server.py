"""Talk to the server the way any MCP client would, without starting a process."""
import pytest
from mcp import Client

from shop_server import server

pytestmark = pytest.mark.anyio


@pytest.fixture
def anyio_backend():
    return "asyncio"


async def test_two_tools_and_no_more():
    async with Client(server) as mcp:
        assert {t.name for t in (await mcp.list_tools()).tools} == {"search_policies", "get_order"}


async def test_order_leaves_out_personal_data():
    async with Client(server) as mcp:
        text = (await mcp.call_tool("get_order", {"order_id": 1012})).content[0].text
    assert "Tide desk" in text and "Hugo" not in text and "@" not in text


async def test_unknown_order_explains_itself():
    async with Client(server) as mcp:
        text = (await mcp.call_tool("get_order", {"order_id": 9999})).content[0].text
    assert "There is no order 9999" in text
