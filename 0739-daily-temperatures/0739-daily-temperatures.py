class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)

        # Store the answer for each day.
        # Initially, assume there is no warmer day ahead,
        # so every value is 0.
        output = [0] * n

        # Monotonic decreasing stack.
        # We store INDEXES, not temperatures.
        stack = []

        # Traverse temperatures from left to right
        for i in range(n):

            # If the current temperature is warmer than the
            # temperature at the index on top of the stack,
            # we have found the next warmer day for that index.
            while stack and temperatures[i] > temperatures[stack[-1]]:

                # Remove the previous day's index
                prev = stack.pop()

                # Calculate how many days we had to wait
                # from the previous day to the current warmer day.
                output[prev] = i - prev

            # Store the current index.
            # It may need to wait for a warmer temperature later.
            stack.append(i)

        return output