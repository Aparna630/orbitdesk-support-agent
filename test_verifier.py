from verifier import Verifier

verifier = Verifier()

answer = "Viewers cannot create API credentials."

sources = [
    "05_api_credentials.md",
    "CASE-1058"
]

status, reason = verifier.verify(answer, sources)

print(status)
print(reason)