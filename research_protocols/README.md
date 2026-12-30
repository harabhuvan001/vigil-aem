# VIGIL-AEM development protocols

This branch extends the immutable original experiment/vigil-fast-prototype baseline at 9a57acfc37fdf6173adc0855520fd536b6ed250f. Original benchmark, code and branches remain unchanged.

The source-only archives here preserve portable research implementations and unit tests for four development protocols. They deliberately exclude generated benchmark outputs, model weights, credentials, private evidence links, and any final test partition.

- inventory-candidate-source.zip: source-observed stock records and matched candidate assignment.
- schema-candidate-source.zip: independent field/unit transformation with paid schema inspection.
- whole-bank-source.zip: source-only time-ordered B0–B4 and reject-all integration.
- matched-recurrence-source.zip: matched static and outcome-adaptive compatibility gates and separate reject-all control; isolated chronology, delayed simulated feedback, benign neighbor and reversal.

Unpack each archive in its own directory. Verify SHA256SUMS and run python -m unittest discover -v. Freeze development protocols with the runner's --freeze-only option. For authorized Colab real-model runs use the pinned original checkout, uv sync --locked, exact adapter.py at src/vigil/inference/local.py, pinned Qwen3-1.7B revision 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e, CPU FP32 greedy seed 42, and the exact frozen manifest hash. The runner refuses inference outside the Colab boundary or on a mismatched manifest. Do not overwrite existing output directories.

These are development diagnostics, not a finished adaptive memory method or evidence of publication readiness. The sparse public cosine threshold is not calibrated. Feedback in the temporal sandbox is a declared delayed reconciliation signal, not a validated real-world channel. Keep empirical claims tied to independently checked private experimental ledgers; never treat scripted controls as model evidence. Do not generate or inspect the final holdout before freezing the full protocol.
