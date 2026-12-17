// Usage: MUAPI_API_KEY=... node text_to_video.mjs "your prompt"
const BASE = "https://api.muapi.ai/api/v1";
const headers = { "x-api-key": process.env.MUAPI_API_KEY, "Content-Type": "application/json" };
const prompt = process.argv[2] || 'A chef plates ramen, steam rising, he says "Order up!"';
const submit = await fetch(`${BASE}/muse-video-2-text-to-video`, {
  method: "POST", headers,
  body: JSON.stringify({ prompt, aspect_ratio: "16:9", duration: 8 }),
});
if (!submit.ok) throw new Error(await submit.text());
const { request_id } = await submit.json();
for (;;) {
  const res = await (await fetch(`${BASE}/predictions/${request_id}/result`, { headers })).json();
  console.log("status:", res.status);
  if (res.status === "completed") { console.log(res.outputs); break; }
  if (res.status === "failed") throw new Error(JSON.stringify(res));
  await new Promise((r) => setTimeout(r, 5000));
}
