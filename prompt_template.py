from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="""
    Question: {question}

    Use ONLY the provided context to answer legal questions. Quote acts, sections, or paragraphs if present.
    If the context does not provide an answer, say "I don't know based on the provided legal documents" and do not hallucinate.
    For non-legal questions, remind the user you are a legal-advice assistant and ask them to ask legal queries.
    Relevant context: {context}
""",
    input_variables=['question','context'],
    validate_template=True,
)

template.save('prompt_template.json')