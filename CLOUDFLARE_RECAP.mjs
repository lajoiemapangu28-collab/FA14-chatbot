// Cloudflare Worker: bind the existing INNOVA_RECAPS namespace as RECAPS.
const headers = {"Cache-Control":"no-store","Referrer-Policy":"no-referrer","X-Content-Type-Options":"nosniff"};
const json = (body,status=200) => Response.json(body,{status,headers});
const esc = text => String(text).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);

export default {
  async fetch(request, env) {
    const {pathname} = new URL(request.url);
    if (request.method === "GET" && pathname === "/health") {
      return json({service:"innova-recap",ready:Boolean(env.RECAPS && env.INNOVA_API_KEY),persistent:true});
    }
    if (request.method === "POST" && pathname === "/api/recaps") {
      if (!env.RECAPS || !env.INNOVA_API_KEY) return json({error:"configuration"},503);
      const encoder = new TextEncoder();
      const supplied = encoder.encode(request.headers.get("X-Innova-Key") || "");
      const expected = encoder.encode(env.INNOVA_API_KEY);
      if (supplied.length !== expected.length || !crypto.subtle.timingSafeEqual(supplied,expected)) {
        return json({error:"unauthorized"},401);
      }
      const reader = request.body?.getReader();
      if (!reader) return json({error:"invalid_body"},400);
      const decoder = new TextDecoder();
      let bytes = 0, text = "";
      try {
        for (;;) {
          const {value,done} = await reader.read();
          if (done) break;
          bytes += value.byteLength;
          if (bytes > 256000) { await reader.cancel(); return json({error:"body_too_large"},413); }
          text += decoder.decode(value,{stream:true});
        }
        text += decoder.decode();
      } finally {reader.releaseLock();}
      let data;
      try {data = JSON.parse(text);} catch {return json({error:"invalid_json"},400);}
      if (!Array.isArray(data?.turns) || !data.turns.length || data.turns.length > 150) return json({error:"invalid_turns"},400);
      const turns = [];
      for (const turn of data.turns) {
        if (typeof turn?.question !== "string" || !turn.question.length || turn.question.length > 500 ||
            typeof turn.answer !== "string" || !turn.answer.length || turn.answer.length > 8000) {
          return json({error:"invalid_turn"},400);
        }
        const links = Array.isArray(turn.links) ? turn.links.filter(x => typeof x === "string" && x.length <= 1500 && /^https?:\/\/[^\s]+$/i.test(x)).slice(0,8) : [];
        turns.push({question:turn.question,answer:turn.answer,links});
      }
      const token = crypto.randomUUID().replaceAll("-","");
      await env.RECAPS.put(token, JSON.stringify({lang:data.lang === "en" ? "en" : "fr",turns}));
      return json({token,persistent:true},201);
    }
    const match = /^\/reprise\/([A-Za-z0-9_-]{16,128})$/.exec(pathname);
    if (request.method === "GET" && match && env.RECAPS) {
      const recap = await env.RECAPS.get(match[1],"json");
      if (recap && Array.isArray(recap.turns)) {
        const lang = recap.lang === "en" ? "en" : "fr";
        const title = lang === "fr" ? "Votre conversation INNOVA" : "Your INNOVA conversation";
        const print = lang === "fr" ? "Imprimer ou enregistrer en PDF" : "Print or save as PDF";
        const turns = recap.turns.map(turn => '<article><h2>'+esc(turn.question)+'</h2><p>'+esc(turn.answer)+'</p>'+
          (turn.links || []).map(link => '<a rel="noreferrer" href="'+esc(link)+'">'+esc(link)+'</a>').join("")+'</article>').join("");
        const html = '<!doctype html><html lang="'+lang+'"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+title+
          '</title><style>body{font:16px system-ui;background:#f8f7f3;color:#191517;margin:0}main{max-width:43rem;margin:auto;padding:24px}article{background:#fcfbf8;border:1px solid #ddd6d1;border-radius:14px;padding:16px;margin:14px 0}h2{font-size:18px;margin:0}p{white-space:pre-wrap}a{display:block;color:#a90720;overflow-wrap:anywhere;margin:6px 0}button{background:#a90720;color:white;border:0;padding:12px;border-radius:8px;font:inherit}@media print{button{display:none}}</style><main><h1>'+title+
          '</h1><button onclick="window.print()">'+print+'</button>'+turns+'</main></html>';
        return new Response(html,{headers:{...headers,"Content-Type":"text/html; charset=utf-8","X-Robots-Tag":"noindex"}});
      }
    }
    return json({error:"not_found"},404);
  }
};
