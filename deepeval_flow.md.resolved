# How DeepEval Works

This diagram visualizes the flow of data when you run a DeepEval test using the `GEval` metric.

```mermaid
graph TD
    classDef default fill:#1E293B,stroke:#475569,stroke-width:2px,color:#F8FAFC
    classDef highlight fill:#3B82F6,stroke:#2563EB,stroke-width:2px,color:#fff
    classDef pass fill:#10B981,stroke:#059669,stroke-width:2px,color:#fff
    classDef fail fill:#EF4444,stroke:#DC2626,stroke-width:2px,color:#fff
    classDef process fill:#64748B,stroke:#475569,stroke-width:2px,color:#fff

    A["📄 Your Test Case<br/>(Input, Actual Output, Expected Output)"] --> C
    B["📏 GEval Metric<br/>(Criteria, Threshold)"] --> C
    
    C("⚙️ DeepEval Prompt Builder<br/>Combines your data and criteria into a scoring prompt"):::process --> D
    
    D["🤖 API Call to Judge LLM<br/>(gemini-2.5-pro evaluates the prompt)"]:::highlight --> E
    
    E("🔍 Response Parser<br/>Extracts Score [0-1] & Reasoning"):::process --> F
    
    F{"⚖️ Is LLM Score<br/>>= Threshold?"}
    
    F -->|Yes| G["✅ Test PASS"]:::pass
    F -->|No| H["❌ Test FAIL<br/>Throws AssertionError"]:::fail
    
    E -.-> I["📝 Outputs the LLM's Reasoning"]
```

## Key Steps

1. **Input Collection**: DeepEval takes the parameters you defined in `LLMTestCase` and the rules you established in your `GEval` metric.
2. **Prompt Construction**: It builds a comprehensive prompt specifically designed to force the LLM to output a quantitative score and a specific justification based *only* on your criteria.
3. **LLM Evaluation**: It makes a standard AI request to the judge model (like Gemini).
4. **Validation**: It scrapes the number the LLM returned and treats it like a standard unit test. If the number exceeds your threshold, the test suite turns green. If not, it turns red and prints the reasoning!
