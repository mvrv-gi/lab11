# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first): for this problem, we define a small coroutine
    # that takes a number n and returns n * 2.
    # Then, we use asyncio.gather to run this coroutine for each number in the input list concurrently.
    # Finally, we return the results as a list in the same order as the input numbers.
    #   ...
    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    async def double(n):
        return n * 2

    results = await asyncio.gather(*(double(n) for n in numbers))
    return list(results)


async def async_doubled(n):
    return n * 2


async def fastest(jobs):
    # Outline: for this problem, we define a small coroutine that takes a label and a delay,
    # sleeps for the delay, and then returns the label.
    # We start all jobs concurrently using asyncio.as_completed and return the label of the
    # first job that finishes.
    #   ...
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)
    async def run(label, delay):
        await asyncio.sleep(delay)
        return label

    coroutines = [run(label, delay) for label, delay in jobs]
    for finished in asyncio.as_completed(coroutines):
        return await finished
    return None


def echo_once(host, port, message):
    # Outline: for this problem, we create a TCP socket in a 'with' statement to ensure it is properly closed after use.
    # We connect to the specified host and port, send the message (encoded to bytes), receive the server's reply, and decode it back to a string before returning it.
    #   ...
    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(message.encode())
        reply = s.recv(4096)
    return reply.decode()


def main():
    # Optional scratch space - try the async parts here, e.g.:
    # print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()