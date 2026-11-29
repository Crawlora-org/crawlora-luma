import { LumaClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new LumaClient({ apiKey });

  const categories = await client.categories({  });
  console.log("categories", categories);
  const places = await client.places({ latitude: 40.7128, longitude: -74.006 });
  console.log("places", places);
