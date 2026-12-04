json.loads() -Converts JSON text into a Python object
json.dumps() - Converts a Python object into JSON text

strict=True
It enables constrained generation for supported models. The model is constrained to follow the supplied schema.

Cover these concepts in your own words:

1. What is JSON and why do LLM applications use it?
   JSON is a language-independent data format used to exchange structured information between applications. It represents data using key-value pairs, arrays and nested objects.

2. Difference between JSON text and a Python dictionary.
   JSON text is a standardized, language-independent string format used for storing and exchanging data, whereas a Python dictionary is an in-memory data structure native to Python for manipulating key-value pairs.
3. json.loads() versus json.dumps().
   json.loads() = converst the data into pythin object
   json.dumps - converts python pbject in json text

4. What is JSON mode?
   enables the reposne to return in json format instead of text.

5. What is JSON Schema?
   JSON Schema defines the structure, validation rules, data type for json

6. Difference between JSON mode and Structured Outputs.
   json mode - returns the vlaue in json syntax
   structured output - takes care of the output with specified fields, types.
7. What does strict=True mean?
   It enables constrained generation for supported models. The model is constrained to follow the supplied schema.

8. Why do we need validation even when an LLM returns JSON?
   json value can still contain missing values, incorrect or unexpected so we need to validate

   # interview questions

   . Why do we use structured output in LLM applications?
   MODEL ANSWER
   It makes model responses predictable and easier for applications to process. Instead of interpreting free-form text, the application can access predefined fields.

9. What is the difference between JSON mode and Structured Outputs?
   MODEL ANSWER
   JSON mode ensures valid JSON syntax but does not guarantee a particular structure. Structured Outputs with a JSON Schema can enforce the specified fields, types and constraints when strict mode is supported.

10. What does json.loads() do?
    MODEL ANSWER
    It parses JSON-formatted text into a Python object, usually a dictionary or list.

11. If the LLM returns valid JSON, why do we still need validation?
    MODEL ANSWER
    Valid JSON can still contain missing fields, unexpected values or incorrect business logic. Validation checks whether the data meets application requirements.

12. What is the purpose of additionalProperties: false?
    MODEL ANSWER
    It prevents the model from returning fields that are not defined in the schema.
