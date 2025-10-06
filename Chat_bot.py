from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from langchain_core.messages import AIMessage,SystemMessage,HumanMessage
from langchain_core.prompts import load_prompt
from rag_retrieval import retrieve

llm = HuggingFaceEndpoint(repo_id='Kwaipilot/KAT-Dev')
model = ChatHuggingFace(llm=llm)

chat_history =[
    SystemMessage(content='you are legal advisor bot espically for INDIA.')
]

prompt_template = load_prompt("./prompt_template.json")

while(True):
    query = input('user :  ')

    if query=='exit':
        break

    context = retrieve(query)
    prompt = prompt_template.format(question=query,context=context)
    chat_history.append(HumanMessage(content=prompt))
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print('bot :  ',result.content)
