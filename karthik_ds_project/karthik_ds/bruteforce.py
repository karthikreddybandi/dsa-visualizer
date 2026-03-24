class BruteForce:
    def search(self, text, pattern):
        result = []

        # Edge cases
        if not text or not pattern:
            return result

        n = len(text)
        m = len(pattern)

        # Traverse text
        for i in range(n - m + 1):
            match = True

            # Compare pattern with substring
            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break

            # If match found
            if match:
                result.append(i)

        return result