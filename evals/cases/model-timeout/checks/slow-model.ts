import { ollamaConnector } from "../src/connectors/ollama";
import { createCooldowns } from "../src/cooldowns";
import { silentLogger } from "../src/log";

const [delayMs, deadlineMs, abortMs] = process.argv.slice(2).map(Number);
const answer = '{"founded":1850}';

/** Answers in the shape asked for, streamed or whole, after staying silent for the delay. */
const reply = (streamed: boolean) => {
  const last = { message: { role: "assistant", content: answer }, done: true };
  const body = `${JSON.stringify(last)}${streamed ? "\n" : ""}`;
  return `HTTP/1.1 200 OK\r\ncontent-type: application/json\r\ncontent-length: ${body.length}\r\nconnection: close\r\n\r\n${body}`;
};
const server = Bun.listen({
  hostname: "127.0.0.1",
  port: 0,
  socket: {
    data(socket, data) {
      const streamed = !data.toString().includes('"stream":false');
      setTimeout(() => {
        socket.write(reply(streamed));
        socket.end();
      }, delayMs);
    },
  },
});
const stop = new AbortController();
if (abortMs) setTimeout(() => stop.abort(), abortMs);
const connector = ollamaConnector({
  baseUrl: `http://127.0.0.1:${server.port}`,
  ...(deadlineMs ? { timeoutMs: deadlineMs } : {}),
})({ cooldowns: createCooldowns(), log: silentLogger });
try {
  const got = await connector.generateJson({
    model: "qwen3:32b",
    system: "s",
    prompt: "p",
    jsonSchema: { type: "object" },
    signal: stop.signal,
  });
  console.log(JSON.stringify({ answer: got }));
} catch (err) {
  console.log(JSON.stringify({ error: String(err) }));
}
process.exit(0);
