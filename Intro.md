## Model Context Protocol
- Model: AI Models(ChatGPT)---> LLM(at its core) ----> At the end of the day any LLM its a Blackbox ----> It tries to just predict what the next word is going to be. For eg. If i just give it a input, and i expect an output in a very simple sense it is just the next word predictor. If i say "Hi" it will say "Hi Shubham".
- It is just a next word or token predictor.

- One short coming in this particular approach ---> It can only produce text, and can just do that only.
- For eg. Can write a message but u have to send it ?? It can give u a email but u have to compose and send it. (This was b4 MCP)
- It can give u a code expected that u can copy and run it.

- Problem: We are more lazy and what that it is able to not only produce but do the next step.
- LLM can give us output based on our input, we were using that output on some places ----> Here the overall usecase of tool come into picture.
- A good example of tool: if u give it(LLM) the capability of searching.

- Chatgpt models have been trained of data which may become old or basically once it has stooped getting trained it does not have the idea of what new things have happened in this world, so giving it a searching tool which can search the latest information on the internet is like providing it a context based on which it can answer u.
- We provide tools as a context to our model so that it can do there work better.
- Best search engine is google search engine which we can integrate with our model.
- Similarily we can have many other tools like: For Google, For email, Google Maps
- And u can write a simple function: In tools.py
- U can make ur overall LLM smarter with tools.

## Context
- It can be tools, prompts and data which can be a context.

## MCP
MCP is an open protocol that standardizes how applications provide context to large language models(LLMs). Think of MCP like a USB-C port for AI applications. Just as USB-C provides a standardized way to connect your devices to various peripherals and accessories, MCP provides a standardized way to connect AI models to different data sources and tools. MCP enables you to build agents and complex workflows on top of LLMs and connects your models with the world.

- MCP Provides:
- A growing list of pre-built integrations that your LLM can directly plug into
- A standardized way to build custom integrations for AI applications
- An open protocol that everyone is free to implement and use
- The flexibility to change between different apps and take your context with you

- I can make my LLM a lot more smarter if i somehow provide it with tools, now what happens is that with me as user we can now make our own tools. We can provide LLM with tools so that we can make it work better overall.
- And there are a lot of common tools that we will want our LLM to have. A lot of people will be writing the same code for the tools. Here so many people are writing same thing again and again its a very big problem bcoz in a way we are just violating the first rule of coding 'Do not repeat yourself' and a lot of times same tools are getting repeat.
- Now lets say there are some minor changes in the way we define these tools then there will be millions of people making these changes, if lets say someone made a mistake ----> Here multiple people will be writing the same tools again and again ----> This is where MCP comes in help.
- MCP in a very simple sense says that u can connect to some server and we can have context there. So context can be in form of 1.Tools 2.Prompts 3.Resources ---> all of these are just providing the context.
- This LLM u want to connect to something which we say as MCP server so that u can get the contexts.
- This is where we want to make ensure that our LLM is getting more and more advanced using these tools, prompts or resources.
- We have a MCP client and a MCP server, here we are just making it a client server architecture. We will be having a client and it will be hitting our server, this is where the word protocol comes into picture.
- If ur LLM is connecting with some server there will be some protocol, like for API we have Rest or HTTP protocol for which we can connect.
- Protocol: How ur LLM as a client will be connecting to ur server so that it can get all these things and this is kind of what comprises of ur MCP application is a practical manner.
- LLM can connect with the help of an MCP client to a MCP server via some protocol which is defined and be able to get access to tools etc. via the same thing.
- Here u don't need to define anything, u will be able to connect with multiple tools in the server, secondly if some changes are there then u don't need to worry bcoz person who is handling it on the server he or she will make the change.
- For eg. if google is providing u a MCP server and github is providing u a MCP server, tommorow they will make sure that they will handle all these changes etc such that if u want to send the email u don't have to worry of it.
- U can just say to ur LLM that hey please send this email to this this person, this is the body and he will be having all the context.
- So this is the basic idea.
- Multiple different different applications are giving there own MCP servers so that u can use the tool inside them or any other thing and make sure that u are able to do stuff on them. ----> It makes it very helpful as u can directly do something on a application, u want to commit to git, just use github MCP server it will be having a tool for commiting. U want to send a email, just connect to google MCP server, it can help u to send the email like gmail MCP server. U want to search something on map, just connect to the google maps server and u can search for the same and get the information. Now with that info ur LLM is smart it got the info/context now it can tell u that this is the info i got please go through it.

- I m creating some AI application using some agentic framework and if i want to connect it to say multiple tools or any other context i could easily connect it with lets say any gmail related MCP, then tools which are related to my search, then if i want any other tool related to my simply maps or github i can just add that instead of defining it again and again.

## Architecture 
- We have a LLM and we try to connect our LLM/ or basically add the functionality of MCP client and then this (LLM + MCP Client) is majorly known as ur MCP host. So for eg. ur Claude Desktop, Co-pilot, Frameworks like Crew AI, Autogen, Agentic AI frameworks, this get connected to ur MCP servers(Client-Server Architecture), this is the protocol via which our info and everything gets transmitted and this can be of two types majorly: Stdio(Standard Input and Output) ---> Which is very much like how to take in everything in ur terminal, or it can be one the server itself then it will connect via HTTP + SSE.
- If it is setup via ur local then it can be easily connected via standard input and output on terminal bcoz this server is started on ur local, whereas if it is on ur server it will be using http or server sent events(SSE)
- Refer here: https://modelcontextprotocol.io/docs/learn/architecture
- Read this entire documentation for better understanding
- The server can have the tools, prompts, some resources, MCP server is a program that provides context to MCP clients

## Before and After MCP 

## Before MCP
- Advantages:
- Super easy to define
- Easily Understandable

- Disadvantages:
- Duplicate Code by everyone or in every project
- Redundant + Prone to failure on change
- Just wrapper around APIs

## After MCP
- Advantages:
- Easy to access and define
- Scalable
- No redundant code
- Access to all common tools and applications
- Less Prone to failure

- Disadvantages:
- Little complex initially
- Many servers run locally
- Less idea on implementation(which is the goal)

## Note:
- We have a MCP server and a gmail API which has also been wrapped around by the MCP Server.
- MCP is genuinely just a wrapper around API's where i know that instead of me defining those tools, resources, prompts gmail will do it for me.
- So will i just instead of defining it myself i will just call this particular MCP server or rather add that to my client and it will be having resources, it will be having prompts, tools and i can easily connect.

- If u will be having many servers then they will be running locally.

- Search for Gmail MCP Server on Github: https://github.com/GongRzhe/Gmail-MCP-Server
- This server is having some tools which u can use like: Send Email, Draft Email, Read Email, Download Attachment, Search Emails, Modify Email, Delete Email, List Email Labels
- This can now be used by any of the AI applications, thus making it very very easy. ---> Maintainable and scalable for anything so if u have a very good application u want it to be used by masses, used very easily, create a MCP server maintain it, make sure that all the functionalities u are able to provide by MCP tool.
- Here these API's are making AI from just a information provider to a task dooer.
- Earlier i was just getting the email and it was just on me how to send it now using this power i could just define a few things and send the same as well.
- If u have ur own application then u will not be able to use MCP bcoz u will have to define ur MCP so if u are experimenting and defining ur own tools for some application initially MCP is not the best way to go bcoz there will be many changes.
- On the other hand if u are using some super common application like gmail, github, maps, search surely go forward and seriously use MCP server instead of defining it urself.

## Serper MCP Server
- https://github.com/garylab/serper-mcp-server

## VS Code is like a MCP host
- How to add MCP server to it ??
- Search for time MCP server ---> Go to its github page, there below u will have a button to integrate/configure it with Vs Code.
- Other way: In window open VS Code, then press Ctrl + Shift + P , and above search for "Add MCP" ---> U will see "Add MCP Server", then u select which kind of server it is "stdio"-->command server, "HTTP"-->local server.
- Select stdio ---> Then it will ask the command to run 
- Enter the command: uvx mcp-server-time
- Then it will ask u for the name there u enter: time-mcp-server
- Then it will ask that if u want to make it global ---> Available in all workspaces, or Workspace ----> Available in this workspace.
- Both will run locally bcoz its stdio
- Now it will create a mcp.json file where it will add the configuration.
- Now in VS Code u have the github copilot u can interact with it that will use ur mcp tool integrated to give u responses.
- While using github copilot we can also click the add context button where u can select the tools that u have in the mcp server to add the context.
- When u click on tool u will get to see many many tools but u only have to add the tool which u have in the MCP server scroll down to find it.
- We can add the tool so that the LLM can use it to get the context.
- U can manually also add the MCP server by adding there configurations in mcp.json file
- Press ctrl+shift+p ---> Then search for Add MCP Server. Click on it ----> U will get the various ways in which u can add ur MCP server.
- LLM can be action taker also along with being information provider by using/integrating MCP tools.