// Data contract for characters (cast.json). Shared by the browser engine and the Node validator.
import { z } from "zod";

const hex = z.string().regex(/^#[0-9a-fA-F]{6}$/, "expected a #rrggbb colour");
export const HAIR_STYLES = ["sidePart", "bob", "long", "ponytail", "tufts", "bun", "curly", "spikyTop", "bald", "beanie", "rainHat",
  "messy", "quiff", "twinTails", "afro", "buzz", "cap", "animeSwept", "fluffy", "spikyUp", "spikyDown", "chunky", "messySpiky", "feathered", "sweptBack", "sideSwept", "curtain", "molded", "pigtails", "longSoft", "bunUp"] as const;
export const PRINTS = ["star", "heart", "bolt", "snowflake", "drop", "flame", "number", "smiley", "stripe"] as const;
export const ACCESSORIES = ["glasses", "roundGlasses", "headphones", "backpack", "hood", "bandana", "badge", "scarf", "headband", "capBack", "wristband", "counter", "necklace", "brooch", "foxEars", "roundEars", "eboshi", "foxTail", "obi", "mask", "catTails", "beard", "lanternHead", "bunnyEars", "beak", "rainbowHair", "wings", "shell"] as const;

const print = { print: z.enum(PRINTS).optional(), printColor: hex.optional(), number: z.string().max(2).optional(), yoke: hex.optional() };   // yoke = a contrasting shoulder panel
const torso = z.discriminatedUnion("kind", [
  z.object({ kind: z.literal("plain"), color: hex, ...print }).strict(),
  z.object({ kind: z.literal("varsity"), color: hex, strip: hex, trim: hex.optional() }).strict(),
  z.object({ kind: z.literal("stripes"), color: hex, color2: hex, bands: z.number().int().min(2).max(12).optional() }).strict(),
  z.object({ kind: z.literal("plaid"), color: hex, color2: hex }).strict(),
  z.object({ kind: z.literal("coat"), color: hex, trim: hex }).strict(),
  // a pullover hoodie: kangaroo pocket, drawstrings, ribbed hem; `trim` = strings and hem
  z.object({ kind: z.literal("hoodie"), color: hex, trim: hex.optional(), ...print }).strict(),
  // a tee with a printed graphic (and a collar line)
  z.object({ kind: z.literal("tee"), color: hex, ...print }).strict(),
  // an open zip jacket over a tee: `inner` = the tee, its print shows between the panels
  z.object({ kind: z.literal("jacket"), color: hex, inner: hex, trim: hex.optional(), ...print }).strict(),
  // a sports jersey: contrasting shoulders and collar, a big number
  z.object({ kind: z.literal("jersey"), color: hex, trim: hex, number: z.string().max(2).optional(), yoke: hex.optional() }).strict(),
]);

export const characterDef = z.object({
  skin: hex,
  hair: z.object({ style: z.enum(HAIR_STYLES), color: hex, accent: hex.optional() }).strict(),   // accent = cap brim, ribbons
  face: z.object({
    eyeColor: hex.optional(),        // iris colour (default dark brown)
    lashes: z.boolean().optional(),  // three small lashes on each eye
    freckles: z.boolean().optional(),
    brows: hex.optional(),           // brow colour (default: dark brown)
  }).strict().optional(),
  accessories: z.array(z.object({ type: z.enum(ACCESSORIES), color: hex, color2: hex.optional() }).strict()).optional(),
  outfit: z.object({
    torso,
    sleeves: z.object({ color: hex, length: z.number().min(0).max(1).optional(), cuff: hex.optional(), stripe: hex.optional() }).strict().optional(),   // stripe = two sporty bands on the upper arm
    legs: z.object({ color: hex, length: z.number().min(0).max(1).optional(), shoes: hex.optional(), sole: hex.optional(), belt: hex.optional() }).strict(),
  }).strict(),
}).strict();

export const castFile = z.record(z.string().regex(/^[a-z][a-zA-Z0-9_]*$/), characterDef);
export type CharacterDef = z.infer<typeof characterDef>;
export type CastFile = z.infer<typeof castFile>;
