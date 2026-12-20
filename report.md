# ДЗ 5

Курдюков Семён. Рассчитываю на 10 баллов.

## 4. Ping на localhost

```console
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' --json '{"jsonrpc":"2.0","method":"initialize","id":1,"params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}'
{"jsonrpc":"2.0","id":1,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' -w 'HTTP %{http_code}' --json '{"jsonrpc":"2.0","method":"notifications/initialized"}'
HTTP 202
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --json '{"jsonrpc":"2.0","method":"tools/list","id":2}'
{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}}]}}
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --json '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"ping","arguments":{}}}'
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}
```

В `inputSchema` видно, что `ping` не принимает аргументов, поэтому передал `{}`.

## 6. Поиск аудитории

```console
$ python -B -m unittest discover -s tests -v
test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK

tools/list
{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --json '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --json '{"jsonrpc":"2.0","method":"tools/call","id":4,"params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'
{"jsonrpc":"2.0","id":4,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
```

## 8. Docker на своём ПК

```console
$ cd starter
$ DOCKER_BUILDKIT=0 docker build -t hw5-clubs .
$ docker run -d --rm --name hw5-clubs -p 127.0.0.1:8000:8000 hw5-clubs
$ docker ps --filter name=hw5-clubs
CONTAINER ID   IMAGE       COMMAND                  CREATED        STATUS                  PORTS                      NAMES
6188dcb6f7bd   hw5-clubs   "python server.py --…"   1 second ago   Up Less than a second   127.0.0.1:8000->8000/tcp   hw5-clubs
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --json '{"jsonrpc":"2.0","method":"tools/list","id":2}'
{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
$ curl -sS http://127.0.0.1:8000/mcp -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --json '{"jsonrpc":"2.0","method":"tools/call","id":3,"params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

## 10. Диалог

Codex CLI, MCP по HTTP на `http://127.0.0.1:8000/mcp`.

```text
Я: По данным MCP-сервера clubs, где встречается клуб с идентификатором orbit?
{"id": "item_3", "type": "mcp_tool_call", "server": "clubs", "tool": "lookup_club_room", "arguments": {"club_id": "orbit"}, "result": {"content": [{"type": "text", "text": "Б-204"}], "structured_content": {"result": "Б-204"}}, "error": null, "status": "completed"}
Codex: Клуб `orbit` встречается в аудитории **Б-204**.
```
