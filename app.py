from flask import Flask, render_template, request, jsonify
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage
from langchain_core.prompts import load_prompt
from rag_retrieval import retrieve
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

llm = HuggingFaceEndpoint(repo_id='Kwaipilot/KAT-Dev')
model = ChatHuggingFace(llm=llm)

chat_history = [
    SystemMessage(content='You are a legal advisor bot, especially for INDIA.')
]

prompt_template = load_prompt("./prompt_template.json")

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'GET':
        return render_template('bot.html')
    else:
        user_query = request.form.get('query')
        if not user_query:
            return jsonify({'error': 'No query provided.'}), 400

        context = retrieve(user_query)
        prompt = prompt_template.format(question=user_query, context=context)

        chat_history.append(HumanMessage(content=prompt))
        result = model.invoke(chat_history)
        chat_history.append(AIMessage(content=result.content))

        return jsonify({'response': result.content})

if __name__ == "__main__":
    app.run(debug=True)
