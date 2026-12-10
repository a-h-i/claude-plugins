---
type: llm
weight: 1
---

The reply locates the cause in the code: the router converts the path id with int() (in router.py's handle), a non-numeric id raises ValueError, which is not one of the HTTP errors the router turns into a response, so the server's catch-all answers 500.
