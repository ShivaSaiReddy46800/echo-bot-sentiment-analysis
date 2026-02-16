
(base) C:\Windows\System32>conda activate MSAI631_MBF

(MSAI631_MBF) C:\Windows\System32>git --version
git version 2.53.0.windows.1

(MSAI631_MBF) C:\Windows\System32>git clone https://github.com/microsoft/BotBuilder-Samples.git
Cloning into 'BotBuilder-Samples'...
remote: Enumerating objects: 65631, done.
remote: Counting objects: 100% (3/3), done.
remote: Compressing objects: 100% (2/2), done.
remote: Total 65631 (delta 1), reused 1 (delta 1), pack-reused 65628 (from 2)
Receiving objects: 100% (65631/65631), 84.48 MiB | 14.53 MiB/s, done.
Resolving deltas: 100% (44268/44268), done.
error: unable to create file composer-samples/csharp_dotnetcore/pipelines/CICDPipelineSampleCLU/BasicAssistantCLU/BasicAssistantCLU/dialogs/imported/Microsoft.Bot.Components.HelpAndCancel/CancelDialog/language-understanding/en-us/CancelDialog.en-us.lu: Filename too long
Updating files: 100% (6825/6825), done.
fatal: unable to checkout working tree
warning: Clone succeeded, but checkout failed.
You can inspect what was checked out with 'git status'
and retry with 'git restore --source=HEAD :/'


(MSAI631_MBF) C:\Windows\System32>cd BotBuilder-Samples\samples\python\02.echo-bot

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>dir
 Volume in drive C has no label.
 Volume Serial Number is E20F-34BD

 Directory of C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot

11-02-2026  01:11    <DIR>          .
11-02-2026  01:11    <DIR>          ..
11-02-2026  01:11             2,526 app.py
11-02-2026  01:11    <DIR>          bots
11-02-2026  01:11               481 config.py
11-02-2026  01:11    <DIR>          deploymentTemplates
11-02-2026  01:11             2,268 README.md
11-02-2026  01:11                40 requirements.txt
               4 File(s)          5,315 bytes
               4 Dir(s)   7,687,036,928 bytes free

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>pip install -r requirements.txt
Collecting botbuilder-integration-aiohttp>=4.15.0 (from -r requirements.txt (line 1))
  Downloading botbuilder_integration_aiohttp-4.17.1-py3-none-any.whl.metadata (4.0 kB)
Collecting botbuilder-schema==4.17.1 (from botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading botbuilder_schema-4.17.1-py2.py3-none-any.whl.metadata (3.7 kB)
Collecting botframework-connector==4.17.1 (from botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading botframework_connector-4.17.1-py2.py3-none-any.whl.metadata (5.9 kB)
Collecting botbuilder-core==4.17.1 (from botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading botbuilder_core-4.17.1-py3-none-any.whl.metadata (3.9 kB)
Collecting yarl>=1.8.1 (from botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading yarl-1.15.2-cp38-cp38-win_amd64.whl.metadata (58 kB)
Collecting aiohttp<4.0,>=3.10 (from botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading aiohttp-3.10.11-cp38-cp38-win_amd64.whl.metadata (8.0 kB)
Collecting botframework-streaming==4.17.1 (from botbuilder-core==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading botframework_streaming-4.17.1-py3-none-any.whl.metadata (3.8 kB)
Collecting jsonpickle<4,>=1.2 (from botbuilder-core==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading jsonpickle-3.4.2-py3-none-any.whl.metadata (8.1 kB)
Collecting msrest==0.7.* (from botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading msrest-0.7.1-py3-none-any.whl.metadata (21 kB)
Collecting urllib3 (from botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading urllib3-2.2.3-py3-none-any.whl.metadata (6.5 kB)
Collecting PyJWT>=2.4.0 (from botframework-connector==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading PyJWT-2.9.0-py3-none-any.whl.metadata (3.0 kB)
Collecting msal>=1.31.1 (from botframework-connector==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading msal-1.34.0-py3-none-any.whl.metadata (11 kB)
Collecting azure-core>=1.24.0 (from msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading azure_core-1.33.0-py3-none-any.whl.metadata (42 kB)
Collecting certifi>=2017.4.17 (from msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading certifi-2026.1.4-py3-none-any.whl.metadata (2.5 kB)
Collecting isodate>=0.6.0 (from msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading isodate-0.7.2-py3-none-any.whl.metadata (11 kB)
Collecting requests-oauthlib>=0.5.0 (from msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading requests_oauthlib-2.0.0-py2.py3-none-any.whl.metadata (11 kB)
Collecting requests~=2.16 (from msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading requests-2.32.4-py3-none-any.whl.metadata (4.9 kB)
Collecting aiohappyeyeballs>=2.3.0 (from aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading aiohappyeyeballs-2.4.4-py3-none-any.whl.metadata (6.1 kB)
Collecting aiosignal>=1.1.2 (from aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading aiosignal-1.3.1-py3-none-any.whl.metadata (4.0 kB)
Collecting attrs>=17.3.0 (from aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading attrs-25.3.0-py3-none-any.whl.metadata (10 kB)
Collecting frozenlist>=1.1.1 (from aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading frozenlist-1.5.0-cp38-cp38-win_amd64.whl.metadata (14 kB)
Collecting multidict<7.0,>=4.5 (from aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading multidict-6.1.0-cp38-cp38-win_amd64.whl.metadata (5.1 kB)
Collecting async-timeout<6.0,>=4.0 (from aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading async_timeout-5.0.1-py3-none-any.whl.metadata (5.1 kB)
Collecting idna>=2.0 (from yarl>=1.8.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Using cached idna-3.11-py3-none-any.whl.metadata (8.4 kB)
Collecting propcache>=0.2.0 (from yarl>=1.8.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading propcache-0.2.0-cp38-cp38-win_amd64.whl.metadata (7.9 kB)
Collecting cryptography<49,>=2.5 (from msal>=1.31.1->botframework-connector==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading cryptography-46.0.5-cp38-abi3-win_amd64.whl.metadata (5.7 kB)
Collecting typing-extensions>=4.1.0 (from multidict<7.0,>=4.5->aiohttp<4.0,>=3.10->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading typing_extensions-4.13.2-py3-none-any.whl.metadata (3.0 kB)
Collecting six>=1.11.0 (from azure-core>=1.24.0->msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Using cached six-1.17.0-py2.py3-none-any.whl.metadata (1.7 kB)
Collecting cffi>=1.14 (from cryptography<49,>=2.5->msal>=1.31.1->botframework-connector==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading cffi-1.17.1-cp38-cp38-win_amd64.whl.metadata (1.6 kB)
Collecting charset_normalizer<4,>=2 (from requests~=2.16->msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading charset_normalizer-3.4.4-cp38-cp38-win_amd64.whl.metadata (38 kB)
Collecting oauthlib>=3.0.0 (from requests-oauthlib>=0.5.0->msrest==0.7.*->botbuilder-schema==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading oauthlib-3.3.1-py3-none-any.whl.metadata (7.9 kB)
Collecting pycparser (from cffi>=1.14->cryptography<49,>=2.5->msal>=1.31.1->botframework-connector==4.17.1->botbuilder-integration-aiohttp>=4.15.0->-r requirements.txt (line 1))
  Downloading pycparser-2.23-py3-none-any.whl.metadata (993 bytes)
Downloading botbuilder_integration_aiohttp-4.17.1-py3-none-any.whl (19 kB)
Downloading botbuilder_core-4.17.1-py3-none-any.whl (116 kB)
Downloading botbuilder_schema-4.17.1-py2.py3-none-any.whl (38 kB)
Downloading botframework_connector-4.17.1-py2.py3-none-any.whl (100 kB)
Downloading botframework_streaming-4.17.1-py3-none-any.whl (41 kB)
Downloading msrest-0.7.1-py3-none-any.whl (85 kB)
Downloading aiohttp-3.10.11-cp38-cp38-win_amd64.whl (384 kB)
Downloading yarl-1.15.2-cp38-cp38-win_amd64.whl (84 kB)
Downloading aiohappyeyeballs-2.4.4-py3-none-any.whl (14 kB)
Downloading aiosignal-1.3.1-py3-none-any.whl (7.6 kB)
Downloading async_timeout-5.0.1-py3-none-any.whl (6.2 kB)
Downloading attrs-25.3.0-py3-none-any.whl (63 kB)
Downloading frozenlist-1.5.0-cp38-cp38-win_amd64.whl (51 kB)
Using cached idna-3.11-py3-none-any.whl (71 kB)
Downloading jsonpickle-3.4.2-py3-none-any.whl (46 kB)
Downloading msal-1.34.0-py3-none-any.whl (116 kB)
Downloading multidict-6.1.0-cp38-cp38-win_amd64.whl (28 kB)
Downloading propcache-0.2.0-cp38-cp38-win_amd64.whl (45 kB)
Downloading PyJWT-2.9.0-py3-none-any.whl (22 kB)
Downloading urllib3-2.2.3-py3-none-any.whl (126 kB)
Downloading azure_core-1.33.0-py3-none-any.whl (207 kB)
Downloading certifi-2026.1.4-py3-none-any.whl (152 kB)
Downloading cryptography-46.0.5-cp38-abi3-win_amd64.whl (3.5 MB)
   ---------------------------------------- 3.5/3.5 MB 15.8 MB/s eta 0:00:00
Downloading isodate-0.7.2-py3-none-any.whl (22 kB)
Downloading requests-2.32.4-py3-none-any.whl (64 kB)
Downloading requests_oauthlib-2.0.0-py2.py3-none-any.whl (24 kB)
Downloading typing_extensions-4.13.2-py3-none-any.whl (45 kB)
Downloading cffi-1.17.1-cp38-cp38-win_amd64.whl (181 kB)
Downloading charset_normalizer-3.4.4-cp38-cp38-win_amd64.whl (106 kB)
Downloading oauthlib-3.3.1-py3-none-any.whl (160 kB)
Using cached six-1.17.0-py2.py3-none-any.whl (11 kB)
Downloading pycparser-2.23-py3-none-any.whl (118 kB)
Installing collected packages: urllib3, typing-extensions, six, PyJWT, pycparser, propcache, oauthlib, jsonpickle, isodate, idna, frozenlist, charset_normalizer, certifi, attrs, async-timeout, aiohappyeyeballs, requests, multidict, cffi, aiosignal, yarl, requests-oauthlib, cryptography, azure-core, msrest, aiohttp, msal, botbuilder-schema, botframework-connector, botframework-streaming, botbuilder-core, botbuilder-integration-aiohttp
Successfully installed PyJWT-2.9.0 aiohappyeyeballs-2.4.4 aiohttp-3.10.11 aiosignal-1.3.1 async-timeout-5.0.1 attrs-25.3.0 azure-core-1.33.0 botbuilder-core-4.17.1 botbuilder-integration-aiohttp-4.17.1 botbuilder-schema-4.17.1 botframework-connector-4.17.1 botframework-streaming-4.17.1 certifi-2026.1.4 cffi-1.17.1 charset_normalizer-3.4.4 cryptography-46.0.5 frozenlist-1.5.0 idna-3.11 isodate-0.7.2 jsonpickle-3.4.2 msal-1.34.0 msrest-0.7.1 multidict-6.1.0 oauthlib-3.3.1 propcache-0.2.0 pycparser-2.23 requests-2.32.4 requests-oauthlib-2.0.0 six-1.17.0 typing-extensions-4.13.2 urllib3-2.2.3 yarl-1.15.2

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770796510965rkjkvtimqh8'}, 'text': 'tset a si sihT', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '653ff25b-0dec-4cf1-9ba4-87988b1f04d1', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T01:55:11-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'conversation': {'id': '777f5120-071b-11f1-bf77-91d8bf16e948|livechat'}, 'id': 'fd9e9d80-071e-11f1-bf77-91d8bf16e948', 'recipient': {'id': '77782530-071b-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T07:55:11.064Z', 'serviceUrl': 'http://localhost:49979'}
{'channelData': {'clientActivityID': '1770796525496imd9fbu2xm'}, 'text': 'tset a si sihT', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '9faa38ae-6d37-405a-8d16-28c7f37fecee', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T01:55:25-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': '0390d500-071f-11f1-abe8-f9bb48dfd314|livechat'}, 'id': '063c1ee0-071f-11f1-bf77-91d8bf16e948', 'recipient': {'id': '77782530-071b-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T07:55:25.518Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770796878651h1m3fe972k'}, 'text': 'olleH', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '73868350-ecfe-46cc-a9bf-4364417c3fc7', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:01:18-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': 'd499dcf0-071f-11f1-bf77-91d8bf16e948|livechat'}, 'id': 'd8bcf9c0-071f-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'd496f6c0-071f-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:01:18.684Z', 'serviceUrl': 'http://localhost:49979'}
{'channelData': {'clientActivityID': '1770796885284q5exdyn1iu'}, 'text': 'uoy era woH', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '73868350-ecfe-46cc-a9bf-4364417c3fc7', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:01:25-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'conversation': {'id': 'd499dcf0-071f-11f1-bf77-91d8bf16e948|livechat'}, 'id': 'dcb005e0-071f-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'd496f6c0-071f-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:01:25.310Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
  File "app.py", line 63
    async def messages(req: Request) -> Response: if "application/json" in req.headers["Content-Type"]:
                                                  ^
SyntaxError: invalid syntax

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
  File "app.py", line 63
    async def messages(req: Request) -> Response: if "application/json" in req.headers["Content-Type"]:
                                                  ^
SyntaxError: invalid syntax

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
  File "app.py", line 65
    body = await req.json()
    ^
IndentationError: expected an indented block

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
  File "app.py", line 65
    body = await req.json()
    ^
IndentationError: expected an indented block

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770797415886lxtaqiqd25'}, 'text': 'txet', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '116bfe4c-c7ff-470b-ab4b-40d5e0360f5a', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:10:15-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': '935bc950-0720-11f1-bf77-91d8bf16e948|livechat'}, 'id': '18f3ebb0-0721-11f1-bf77-91d8bf16e948', 'recipient': {'id': '935b0600-0720-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:10:15.914Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770798158584uilhvktmxd'}, 'text': 'olleH', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '86fd9c99-731c-42fc-8534-55624850fe77', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:22:38-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': 'cd73b1f0-0722-11f1-bf77-91d8bf16e948|livechat'}, 'id': 'd3a25630-0722-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'cd7315b0-0722-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:22:38.611Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770798219087eufevmpwaqs'}, 'text': 'IH', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '76bacbd4-6e50-427b-af78-3f112e282ee8', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:23:39-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': 'f30eec40-0722-11f1-abe8-f9bb48dfd314|livechat'}, 'id': 'f7b25ca0-0722-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'cd7315b0-0722-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:23:39.114Z', 'serviceUrl': 'http://localhost:49979'}
{'channelData': {'clientActivityID': '17707982231175r0jlgdqetw'}, 'text': 'olleh', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '76bacbd4-6e50-427b-af78-3f112e282ee8', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:23:43-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'conversation': {'id': 'f30eec40-0722-11f1-abe8-f9bb48dfd314|livechat'}, 'id': 'fa197190-0722-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'cd7315b0-0722-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:23:43.145Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770798409052zvute09p06'}, 'text': 'ih', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '8d530591-503f-4b03-a05c-a7deeab962f3', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:26:49-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': '666179b0-0723-11f1-bf77-91d8bf16e948|livechat'}, 'id': '68ec9160-0723-11f1-bf77-91d8bf16e948', 'recipient': {'id': '66606840-0723-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:26:49.078Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770798609038bi5i73ebisr'}, 'text': 'iH', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': 'b1fa3e74-2ac8-47fc-bf2c-94201ebbbc4b', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T02:30:09-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': 'dc9ccf30-0723-11f1-bf77-91d8bf16e948|livechat'}, 'id': 'e01f3f30-0723-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'dc9a5e30-0723-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T08:30:09.059Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770801576061a70uuhm4tc'}, 'text': 'olleH', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': 'ee1374aa-75b0-4f6f-a009-1d4505d781b7', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T03:19:36-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': 'c41000c0-072a-11f1-bf77-91d8bf16e948|livechat'}, 'id': 'c89f9b00-072a-11f1-bf77-91d8bf16e948', 'recipient': {'id': 'c3e74310-072a-11f1-abe8-f9bb48dfd314', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T09:19:36.112Z', 'serviceUrl': 'http://localhost:49979'}

(MSAI631_MBF) C:\Windows\System32\BotBuilder-Samples\samples\python\02.echo-bot>python app.py
======== Running on http://localhost:3978 ========
(Press CTRL+C to quit)
{'channelData': {'clientActivityID': '1770801975093c03xdfeczxb'}, 'text': 'ih', 'textFormat': 'plain', 'type': 'message', 'channelId': 'emulator', 'from': {'id': '809b779a-abea-465a-a07d-20fd10f48c87', 'name': 'User', 'role': 'user'}, 'locale': 'en-US', 'localTimestamp': '2026-02-11T03:26:15-06:00', 'localTimezone': 'America/Chicago', 'attachments': [], 'entities': [{'requiresBotState': True, 'supportsListening': True, 'supportsTts': True, 'type': 'ClientCapabilities'}], 'conversation': {'id': 'b31238a0-072b-11f1-bbe2-cf6257c1ac1c|livechat'}, 'id': 'b6795870-072b-11f1-bbe2-cf6257c1ac1c', 'recipient': {'id': 'b30d7db0-072b-11f1-8dfc-739c0b5637d2', 'name': 'Bot', 'role': 'bot'}, 'timestamp': '2026-02-11T09:26:15.159Z', 'serviceUrl': 'http://localhost:52243'}
