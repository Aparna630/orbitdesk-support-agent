class Verifier:

    def verify(self, answer, documents):

        # Empty answer
        if not answer.strip():
            return False, "Empty answer"

        # No retrieved documents
        if len(documents) == 0:
            return False, "No supporting documents found"

        answer_lower = answer.lower()

        # Build evidence text from retrieved docs
        evidence = ""

        for doc in documents:
            evidence += doc["content"].lower()
            evidence += "\n"

        # Simple contradiction check
        if "viewer can create api credentials" in answer_lower:

            if "viewers cannot create api credentials" in evidence:
                return False, (
                    "Answer contradicts KB-005 and CASE-1058"
                )

        # Generic unsupported detection
        supported = False

        answer_words = answer_lower.split()

        for word in answer_words:

            if len(word) < 6:
                continue

            if word in evidence:
                supported = True
                break

        if not supported:
            return False, (
                "Answer is not clearly supported "
                "by retrieved evidence"
            )

        return True, "Answer supported by retrieved evidence"