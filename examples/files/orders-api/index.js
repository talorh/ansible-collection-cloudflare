export default {
  async fetch(request, env) {
    const maintenance = await env.SETTINGS?.get("maintenance");
    if (maintenance === "on") {
      return new Response("We'll be back soon.", { status: 503 });
    }
    return Response.json({ ok: true });
  },
};
