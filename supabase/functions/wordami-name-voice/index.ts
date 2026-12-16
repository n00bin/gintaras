// Wordami name voice: puts a first name into one of the course's own sentences, has Google read it in that line's voice, and
// saves the recording for everyone with that name. Nothing says who asked: no name is written to a log or a table.
// Limits: only sentences in lines.ts, only Latin letters in a name, and a daily number per internet address (scrambled) and in all.
import { createClient } from "npm:@supabase/supabase-js@2.45.4";
import { LINES } from "./lines.ts";

const VOICES: Record<string, string> = { ona: "Achernar", leonas: "Iapetus" };
const CODE: Record<string, string> = { lt: "lt-LT", es: "es-US", fr: "fr-FR" };
const ORIGINS = ["https://n00bin.github.io"];
const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);

async function hex(text: string, bytes = 16) {
  const d = new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(text)));
  return [...d].slice(0, bytes).map((x) => x.toString(16).padStart(2, "0")).join("");
}

Deno.serve(async (req) => {
  const origin = req.headers.get("origin") ?? "";
  const cors = { "access-control-allow-origin": ORIGINS.includes(origin) ? origin : ORIGINS[0], "access-control-allow-headers": "content-type, apikey, authorization", "access-control-allow-methods": "POST, OPTIONS", vary: "origin" };
  const no = (status: number, why: string) => new Response(JSON.stringify({ error: why }), { status, headers: { ...cors, "content-type": "application/json" } });
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  if (req.method !== "POST") return no(405, "POST only");
  if (!ORIGINS.includes(origin)) return no(403, "not from the app");
  try {
    const { lang, line, g, voice, form } = await req.json();
    const entry = typeof lang === "string" && typeof line === "string" && Object.hasOwn(LINES, lang) && Object.hasOwn(LINES[lang], line) ? LINES[lang][line] : null;
    if (!entry || !entry[1].includes(voice)) return no(400, "unknown line");
    if (typeof form !== "string" || !/^[\p{Script=Latin}][\p{Script=Latin}' -]{0,23}$/u.test(form)) return no(400, "that name can't be read");
    const sentence = g === "f" && entry[2] ? entry[2] : entry[0];
    const path = `${lang}/${voice}/${await hex([lang, voice, sentence, form].join("|"))}.mp3`;
    const audio = { ...cors, "content-type": "audio/mpeg", "cache-control": "public, max-age=31536000, immutable" };
    const saved = await sb.storage.from("name-voice").download(path);
    if (saved.data) return new Response(saved.data, { headers: audio });

    const text = sentence.replace(/\{(nom|voc|ins)\}/, form).replace(/[\u00a0\u202f]/g, " "); // French puts a narrow space before ? and !
    const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim();
    const { data: allowed, error } = await sb.rpc("wordami_name_voice_take", { who: await hex(Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")! + new Date().toISOString().slice(0, 10) + ip), letters: text.length });
    if (error) throw new Error("limit check failed");
    if (!allowed) return no(429, "enough for today");

    const r = await fetch("https://texttospeech.googleapis.com/v1/text:synthesize", {
      method: "POST", headers: { "content-type": "application/json", "x-goog-api-key": Deno.env.get("WORDAMI_TTS_KEY")! },
      body: JSON.stringify({ input: { text }, voice: { languageCode: CODE[lang], name: `${CODE[lang]}-Chirp3-HD-${VOICES[voice] ?? voice[0].toUpperCase() + voice.slice(1)}` }, audioConfig: { audioEncoding: "MP3" } }),
    });
    if (!r.ok) return no(502, "the voice service said " + r.status);
    const bytes = Uint8Array.from(atob((await r.json()).audioContent), (c) => c.charCodeAt(0));
    await sb.storage.from("name-voice").upload(path, bytes, { contentType: "audio/mpeg", cacheControl: "31536000", upsert: true });
    return new Response(bytes, { headers: audio });
  } catch (_e) {
    return no(500, "could not make it");
  }
});
