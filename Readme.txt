benefits of Structured Output
==============================
1. Clear and easy to read: Responses follow a predefined structure.
2. Easy integration: If LLM output is used as input for another system, it should follow the expected format.
3. Predictable responses: You know which fields to expect in the response.
4. Reduced manual parsing: Applications don't need to rely on extracting information from free-form text.
    Exmaple: "Summarize this text and give me 3 key points."
                Here is the summary:
                AI is transforming software development...
                Key Points:
                i. AI helps developers write code.
                ii. AI assists with debugging.
                iii. AI improves productivity.
    Now, if your application wants to display only the summary or extract the key points, 
    you need to write additional parsing logic to identify these sections from the text.

5. Data validation: You can enforce required fields, data types, and constraints.

6. Better automation: Structured responses can be used directly in workflows, APIs, databases, and business processes.
