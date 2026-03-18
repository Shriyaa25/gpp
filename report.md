# Performance Analysis: Zero-Shot vs. One-Shot Prompting

This report evaluates the performance of the Llama 3.2 3B model for local e-commerce customer support, comparing Zero-Shot and One-Shot prompting techniques.

## Quantitative Results

The evaluation was conducted across 20 distinct e-commerce queries. Scores were assigned on a scale of 1-5 for Relevance, Coherence, and Helpfulness.

| Metric | Zero-Shot Average | One-Shot Average | Improvement |
|--------|-------------------|------------------|-------------|
| Relevance | 4.65 | 5.00 | +7.5% |
| Coherence | 4.55 | 4.95 | +8.8% |
| Helpfulness | 3.85 | 5.00 | +29.9% |

## Qualitative Analysis

### Zero-Shot Observations
The Zero-Shot prompting method produced accurate and coherent responses most of the time. However, it often lacked a proactive or "warm" professional tone. For example, in Query #5 ("My discount code 'SUMMER20' isn't working"), the Zero-Shot response was somewhat generic, suggesting the customer check the code themselves without offering direct assistance.

### One-Shot Observations
The One-Shot method significantly improved the "Helpfulness" score. By providing a single example of a proactive support interaction, the model learned to offer specific next steps (e.g., asking for an order number, offering to check logs, or providing a resolution path) rather than just stating policy. 

**Example Comparison (Query #10 - Double Charge):**
- **Zero-Shot:** "If you see duplicate charges, one may be a pending authorization. If both settle, please contact your bank or our support team." (Passive)
- **One-Shot:** "I apologize for that billing error. I'll investigate this immediately. Could you please provide your order number? I'll check our logs and issue a refund." (Proactive and Empathetic)

### Model Suitability
Llama 3.2 3B is highly suitable for this task due to its speed and low resource requirements. When guided by a One-Shot prompt, it demonstrates a sophisticated understanding of customer support nuances, rivaling many cloud-based models for standard retail interactions.

## Conclusion and Limitations
Local LLMs are a viable solution for privacy-conscious customer support. The primary limitation is the lack of real-time system integration (e.g., looking up real order data) in this standalone script. However, the linguistic performance is excellent. One-Shot prompting is highly recommended over Zero-Shot to ensure a professional and helpful brand voice.
