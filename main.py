ENTRY = "Formula: =UNIQUE(FILTER(A2:C100,A2:A100<>\"\")) Example: rows Ana|10, Ana|10, Ben|5 -> Ana|10, Ben|5. Use when a pasted list has duplicate rows to clean before reporting. Errors: check range covers all rows, numbers stored as text won't match, blank rows removed by the filter."
print(ENTRY)
