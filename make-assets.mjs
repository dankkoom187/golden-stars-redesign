/**
 * Готовит фотографии для прототипа: AVIF/WebP в двух размерах + assets/photos.json.
 * Источники — реальные фото клуба, сохранённые в ../_materials/golden-stars.
 * Запуск: node make-assets.mjs
 */
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = path.dirname(fileURLToPath(import.meta.url));
const SOURCE = path.resolve(ROOT, "../_materials/golden-stars");
const OUT = path.join(ROOT, "assets/photos");
const require = createRequire(path.resolve(ROOT, "../_tools/package.json"));
const sharp = require("sharp");

const PHOTOS = [
  {
    slug: "hero-gymnast",
    file: "hero-gymnast.jpg",
    widths: [720, 1100],
    alt: "Гимнастка клуба «Золотые Звёздочки» выполняет упражнение на соревнованиях",
  },
  {
    slug: "founder",
    file: "founder.jpg",
    widths: [520, 800],
    alt: "Оксана Шумилова, основатель клуба «Золотые Звёздочки», мастер спорта России",
  },
  {
    slug: "team",
    file: "team.jpg",
    widths: [800, 1200],
    alt: "Команда тренеров клуба «Золотые Звёздочки»",
  },
  {
    slug: "coaching",
    file: "coaching.jpg",
    widths: [800, 1200],
    alt: "Тренер помогает юным гимнасткам выполнить растяжку в зале",
  },
  {
    slug: "ribbon-dark",
    file: "ribbon-dark.jpg",
    widths: [720, 1100],
    alt: "Гимнастка с лентой в тёмном зале",
  },
  {
    slug: "hall",
    file: "hall.jpg",
    widths: [720, 1100],
    alt: "Тренер и юные гимнастки в зале клуба",
  },
  ...["team-01","team-02","team-03","team-04","team-05","team-06","team-07","team-08"].map((slug, i) => ({
    slug,
    file: `${slug}.jpg`,
    widths: [640, 1100],
    alt: [
      "Юные гимнастки клуба с наградами на турнире",
      "Команда клуба с медалями и флагом",
      "Тренер и команда на построении",
      "Команда гимнасток на ковре",
      "Команда клуба на сцене",
      "Тренер с юными гимнастками в зале",
      "Групповое упражнение гимнасток",
      "Групповая композиция на тренировке",
    ][i],
  })),
  ...["stage-01","stage-02","stage-03","stage-04","stage-05","stage-06","stage-07","stage-08","stage-09","stage-10"].map((slug, i) => ({
    slug,
    file: `${slug}.jpg`,
    widths: [640, 1100],
    alt: [
      "Юные гимнастки с дипломами на турнире",
      "Упражнение с мячом на соревнованиях",
      "Гимнастка с подарками после турнира",
      "Упражнение с лентой в тёмном зале",
      "Две гимнастки с медалями после турнира",
      "Гимнастка с грамотой и подарком",
      "Выступление с полотном",
      "Юная гимнастка с лентой",
      "Выступление с лентой на сцене",
      "Прыжок с лентой на турнире",
    ][i],
  })),
  ...["hall-01","hall-02","hall-03","hall-04","hall-05","hall-06","hall-07","hall-08","hall-09"].map((slug, i) => ({
    slug,
    file: `${slug}.jpg`,
    widths: [640, 1100],
    alt: [
      "Упражнение с обручем в тёмном зале",
      "Парная растяжка на тренировке",
      "Силуэт гимнастки в тёмном зале",
      "Растяжка с мячом на ковре",
      "Юная гимнастка с обручем",
      "Продольный шпагат на тренировке",
      "Упражнение с лентой на тренировке",
      "Баланс с лентой",
      "Упражнение с обручем в зале",
    ][i],
  })),
  {
    slug: "group-awards",
    file: "group-awards.jpg",
    widths: [640, 1100],
    alt: "Гимнастка с медалями и подарками после турнира",
  },
  {
    slug: "stage-pair",
    file: "stage-pair.jpg",
    widths: [640, 1100],
    alt: "Парное выступление с обручем",
  },
];

await mkdir(OUT, { recursive: true });
const manifest = [];

for (const photo of PHOTOS) {
  const input = path.join(SOURCE, photo.file);
  const image = sharp(input).rotate();
  const meta = await image.metadata();
  const outputs = [];
  let largest = { width: 0, height: 0 };

  for (const width of photo.widths) {
    const realWidth = Math.min(width, meta.width);
    const buffer = await sharp(input)
      .rotate()
      .resize({ width: realWidth, withoutEnlargement: true })
      .toBuffer({ resolveWithObject: true });
    const h = buffer.info.height;
    const w = buffer.info.width;

    await sharp(buffer.data).avif({ quality: 52, effort: 4 }).toFile(path.join(OUT, `${photo.slug}-${realWidth}.avif`));
    await sharp(buffer.data).webp({ quality: 80 }).toFile(path.join(OUT, `${photo.slug}-${realWidth}.webp`));
    outputs.push(realWidth);
    if (w > largest.width) largest = { width: w, height: h };
  }

  manifest.push({
    slug: photo.slug,
    widths: outputs,
    width: largest.width,
    height: largest.height,
    alt: photo.alt,
  });
  console.log(`${photo.slug}: ${outputs.join(", ")} px`);
}

await writeFile(path.join(ROOT, "assets/photos.json"), JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nГотово: ${manifest.length} фото, manifest → assets/photos.json`);
