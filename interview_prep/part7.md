# LLMs & Gen AI

## 1. What is an LLM?

LLM stands for Large Language Model.

It is an AI model trained on large amounts of text data to understand and generate human-like language.

Examples:

- GPT
- Gemini
- Llama
- Claude
  LLMs can:
- Answer questions.
- Summarize documents.
- Generate code.
- Classify text.
- Extract information.
- Understand and generate natural language.
  How does an LLM work?
  At a simplified level:

1. It receives text as input.
2. Text is broken into tokens.
3. Tokens are converted into numerical representations.
4. The model processes the context using neural network layers.
5. It predicts the next token.
6. This continues until the response is generated.
   What is a token?
   A token is a unit of text processed by an LLM.

It may be:

- A complete word.
- Part of a word.
- Punctuation.
- A number or symbol.

For example, the sentence:
_Python is useful for automation._
is broken into tokens according to the model's tokenizer. Tokens are not necessarily individual words.

### What is a context window?

The context window is the amount of input and output token information a model can handle in a particular interaction.

Larger context windows allow models to process more information, but they don't guarantee perfect understanding or accuracy.

### What is temperature?

Temperature controls the randomness of generated responses.
Temperature Behaviour
Low More predictable and consistent
High More varied and creative

For invoice extraction, a lower temperature is generally preferable because we want consistent output.

For creative writing, a higher temperature may be useful.

"An LLM is a large language model trained on extensive text data to understand and generate language. It processes text as tokens and predicts subsequent tokens based on the context. Examples include GPT, Gemini and Llama."

## 2. What is a Transformer and Attention?

Understand the basics
Most modern LLMs are based on the Transformer architecture.

The Transformer uses a mechanism called attention.

**What is attention?**
Attention helps the model determine which parts of the input are important when processing a particular token.

Example:
"The customer paid the invoice because it was overdue."

The model needs to understand that "it" refers to the invoice.
Attention helps model relationships between different words and tokens in context.

**What are embeddings?**
Embeddings are numerical vector representations of text, images or other information.
They help represent semantic meaning in a form that computers can process.
For example:

- "Invoice payment"
- "Payment of an invoice"

These phrases have similar meanings, so their embeddings may be close in vector space.

Embeddings are useful for:

- Semantic search.
- Document retrieval.
- Recommendation systems.
- RAG applications.
- Finding similar documents.

"Embeddings convert text into numerical vectors that capture semantic relationships. Similar pieces of text tend to have similar vector representations. They are commonly used in semantic search and RAG systems."

## 3. What is Prompt Engineering?

Prompt engineering means designing clear instructions and inputs to get useful outputs from an LLM.

Weak prompt:
Read this invoice.

Better prompt:
Extract the following information
from this invoice:

1. Invoice ID
2. Vendor name
3. Invoice date
4. Total amount
5. Payment status

Return the result in JSON format.
Do not invent missing information.

The second prompt provides:

- Clear instructions.
- Required fields.
- Output format.
- Restrictions.
  Important prompt techniques
  Technique Meaning
  Zero-shot Give instructions without examples
  Few-shot Provide a few examples
  Role prompting Give the model a role
  Structured output Ask for JSON or a defined schema
  Chain-of-thought prompting Encourage stepwise reasoning; don't rely on hidden reasoning being exposed

Example: Finance automation
You can ask an LLM to classify emails:
Classify this email into one category:

- Invoice Query
- Payment Confirmation
- Refund Request
- General Enquiry

Return only JSON:

{
"category": "",
"priority": ""
}

Interview answer
"Prompt engineering is the process of designing effective instructions for an LLM. I focus on clear tasks, relevant context, constraints and structured output formats. This is especially useful when extracting information or classifying business documents."

## 4. RAG – Retrieval-Augmented Generation

Very high priority
This is one of the most important concepts to prepare because you have mentioned RAG in your skills.

RAG combines information retrieval with an LLM.

It allows an LLM to answer questions using external documents or knowledge sources.
Why do we need RAG?
Imagine a company has thousands of internal documents:

- Invoice processing guidelines.
- Payment policies.
- Employee manuals.
- Vendor contracts.
- Finance procedures.
  A general LLM may not know the company's private internal policies.

We can build a RAG system that retrieves relevant documents and provides them to the LLM as context.
RAG architecture
RAG pipeline

1. Documents
   PDFs, Word files, company policies
2. Chunking
   Split documents into smaller sections
3. Embeddings
   Convert chunks into numerical vectors
4. Vector Database
   Store vectors and associated document information
5. User Question
   Example: What is our refund policy?
6. Retrieval
   Find the most relevant document chunks
7. LLM
   Question + retrieved context are passed to the model
8. Generated Answer
   Answer grounded in retrieved information

## 5. RAG vs Fine-tuning

Very high priority
This is a common interview question.

They are different approaches to improving an AI application's performance.
RAG Fine-tuning
Retrieves external information Trains a model further on a dataset
Doesn't inherently change model weights Updates model weights
Useful for private or frequently changing knowledge Useful for adapting behaviour, style or task performance
Documents can be updated independently Training may need to be repeated for new knowledge
Requires retrieval infrastructure Requires training data and compute

Example
RAG: A finance assistant needs to answer questions using the company's latest payment policies.

Fine-tuning: A model needs to consistently classify financial emails into specific categories or follow a specialised output style.

Important: Fine-tuning isn't usually the best way to keep an LLM updated with changing company documents. RAG is generally more suitable for that.
Interview answer
"RAG provides external knowledge to an LLM at query time, while fine-tuning further trains a model on a specific dataset. I would use RAG when the application needs access to frequently updated documents, and fine-tuning when I need to adapt a model's behaviour or performance for a specific task."

## 6. Fine-tuning – Basic understanding

Know the concept; don't overclaim experience
Fine-tuning means taking a pretrained model and training it further on a smaller, task-specific dataset.

Example:

A company has 10,000 labelled emails:
Email Label
Please share my invoice Invoice Query
Payment completed Payment Confirmation
I want my money back Refund Request

You can use this labelled dataset to adapt a model for the classification task.
Basic fine-tuning workflow

1. Select a pretrained model.
2. Prepare and clean the dataset.
3. Split data into training and validation sets.
4. Tokenize the text.
5. Train the model on the task-specific data.
6. Evaluate performance.
7. Deploy the model.

What is LoRA?
LoRA stands for Low-Rank Adaptation.

It is a parameter-efficient fine-tuning technique that trains a smaller set of additional parameters rather than updating all model parameters.

It can reduce training memory and computational requirements.
What is overfitting?
Overfitting happens when a model learns the training examples too closely and performs poorly on new, unseen data.

Ways to reduce it:

- Use validation data.
- Use appropriate regularization.
- Avoid training for too long.
- Improve dataset quality.
- Monitor evaluation metrics.

How to answer if asked whether you've fine-tuned an LLM
Don't claim that you have performed full LLM fine-tuning if you haven't.

A good answer:

"I understand the fine-tuning workflow, including preparing labelled datasets, tokenization, training, evaluation and parameter-efficient techniques like LoRA. My stronger hands-on experience is in working with AI applications, NLP and RAG rather than independently fine-tuning large language models."

That answer is technically honest and still demonstrates knowledge.

## 7. Hallucinations and reliability

Must know
An AI hallucination occurs when a model generates information that sounds convincing but is incorrect or unsupported.

Example:

A finance assistant is asked:

"What is the payment due date for invoice 101?"

The model invents a date even though the invoice data doesn't contain one.

This is dangerous in financial operations.
How can we reduce hallucinations?

1. Use RAG with reliable source documents.
2. Provide clear instructions.
3. Ask the model to say when information is unavailable.
4. Validate generated JSON and extracted values.
5. Verify important outputs against the original source.
6. Use human approval for sensitive financial actions.
7. Maintain source references and audit logs.

Important: RAG reduces the risk of unsupported answers but does not completely eliminate hallucinations.

Interview answer
"Hallucination is when an LLM generates incorrect or unsupported information. I would reduce the risk using reliable retrieved context, structured output validation, source verification and human review for important financial decisions."

AI-powered invoice automation

1. Invoice upload
   User uploads a PDF invoice.
2. Information extraction
   AI extracts vendor, invoice ID, date and amount.
3. Structured output
   LLM returns the extracted information in JSON.
4. Python validation
   Python checks required fields, amount format and invoice ID.
5. Database verification
   SQL checks whether the invoice already exists and compares it with purchase order data.
6. Exception handling
   Missing fields or mismatches are flagged for human review.
7. Report generation
   Pandas generates an Excel report for the finance team.

Likely question
"How can Generative AI help automate finance processes?"

Suggested answer:

"Generative AI can help extract information from invoices, classify emails, summarize financial documents and answer questions based on company policies. I would combine an LLM with Python, APIs and database validation. For sensitive operations like payment approvals, I would retain human verification and proper audit logs."

## 8. How to connect an LLM to Python

You should understand the general workflow, even if you haven't built an LLM API integration independently.

Simplified example using an OpenAI-compatible client:

```
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="YOUR_MODEL",
    messages=[
        {
            "role": "user",
            "content": "Classify this email as Invoice Query or Payment Confirmation."
        }
    ]
)

print(response.choices[0].message.content)
```

## 9. Likely interview questions

These are the questions I'd prioritise for tomorrow.
Question Short model answer
What is an LLM? A model trained on large amounts of data to understand and generate language.
What is a token? A unit of text processed by an LLM.
What are embeddings? Numerical vector representations of information.
What is a Transformer? A neural network architecture that uses attention mechanisms to process sequences.
What is prompt engineering? Designing instructions to obtain useful and reliable model outputs.
What is RAG? Combining document retrieval with LLM generation.
Why use a vector database? To store and search embeddings based on similarity.
What is chunking? Splitting large documents into smaller sections for retrieval.
RAG vs fine-tuning? RAG retrieves external knowledge; fine-tuning adapts model weights.
What is LoRA? A parameter-efficient fine-tuning technique.
What is hallucination? Generating convincing but incorrect or unsupported information.
How can AI help finance automation? Invoice extraction, email classification, document summarization and reconciliation assistance.

LLM: Understands and generates human language using learned patterns.
Embeddings: Convert text into numerical vectors.
Prompt engineering: Writing clear instructions for an AI model.
RAG: Chunking → Embeddings → Vector database → Retrieval → LLM response.
Fine-tuning: Further training a pretrained model for a specific task.
LoRA: Efficient fine-tuning with fewer trainable parameters.
Hallucination: Incorrect or unsupported AI output; validate important results.
Finance application: Combine AI extraction with Python validation, SQL checks and human approval.
