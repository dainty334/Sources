// Export a manuscript chapter note to Word in the D-005 Manuscript Format.
//
// Usage (from the vault root):
//   node tools/build-docx.js "Manuscript/<Chapter note>.md" ["Manuscript/<Chapter> (Revised).docx"]
//
// Exports from the first "# CHAPTER" heading up to the first "---" line after it
// (or the end of the note), so frontmatter, callouts and appendix tables stay out.
// Add --chapter-iii for the Chapter III format: a plain centered chapter title, ## to ####
// as Heading 1 to 3, and space after each paragraph.
// Images: ![[file in attachments.png|width in pixels]], with the caption as the next *line*.
// Markdown handled: #/##/### headings, paragraphs, "- " bullets, "1. " numbered
// lists, | pipe | tables |, **bold**, *italic*, and [placeholders] (highlighted yellow).
const fs = require('fs');
const path = require('path');
const JSZip = require('jszip');
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType,
  LevelFormat, Footer, PageNumber, ImageRun, Table, TableRow, TableCell, WidthType, BorderStyle,
} = require('docx');

const chapterIII = process.argv.includes('--chapter-iii');
const [src, outArg] = process.argv.slice(2).filter((a) => a !== '--chapter-iii');
if (!src) {
  console.error('error: missing note path. Usage: node tools/build-docx.js "Manuscript/<note>.md" [out.docx]');
  process.exit(2);
}
const out = outArg || src.replace(/ \((Revised Draft|Unrevised|Draft)\)\.md$|\.md$/, ' (Revised).docx');

const text = fs.readFileSync(src, 'utf8').replace(/^﻿/, ''); // tolerate a UTF-8 BOM
const start = text.search(/^# CHAPTER/m);
if (start < 0) {
  console.error(`error: no "# CHAPTER" heading in ${src}. Add one where the exported text should begin.`);
  process.exit(1);
}
const endIdx = text.indexOf('\n---\n', start);
const lines = text.slice(start, endIdx < 0 ? undefined : endIdx).trim().split(/\r?\n/);

const FONT = 'Times New Roman';
const SIZE = 24; // 12 pt
const LINE = 480; // double spacing
const AFTER = chapterIII ? 240 : 0;

// `base` adds run options to every run (for example { size: 20 } or { bold: true } in tables).
// `plainBrackets` keeps [text] unhighlighted, for APA descriptors such as [Mobile app] in a bibliography.
function runs(s, base = {}, plainBrackets = false) {
  const result = [];
  const re = /(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|\[[^\]]+\])/g;
  let last = 0, m;
  while ((m = re.exec(s))) {
    if (m.index > last) result.push(new TextRun({ ...base, text: s.slice(last, m.index) }));
    const t = m[0];
    if (t.startsWith('**')) result.push(new TextRun({ ...base, text: t.slice(2, -2), bold: true }));
    else if (t.startsWith('*')) result.push(new TextRun({ ...base, text: t.slice(1, -1), italics: true }));
    else result.push(new TextRun({ ...base, text: t, ...(plainBrackets ? {} : { highlight: 'yellow' }) }));
    last = m.index + t.length;
  }
  if (last < s.length) result.push(new TextRun({ ...base, text: s.slice(last) }));
  return result;
}

const TEXT_WIDTH = 12240 - 2160 - 1440; // page width minus left and right margins (DXA)
const TABLE_SIZE = 20; // 10 pt, single-spaced, so wide matrices fit the page

// Markdown pipe table -> Word table. The first row is the header; the |---| row is dropped.
function buildTable(rows) {
  const cells = rows.map((r) => r.replace(/^\||\|$/g, '').split('|').map((c) => c.trim()));
  const body = cells.filter((c) => !c.every((x) => /^:?-{3,}:?$/.test(x)));
  const cols = Math.max(...body.map((c) => c.length));
  const width = Math.floor(TEXT_WIDTH / cols);
  const border = { style: BorderStyle.SINGLE, size: 4, color: '000000' };
  const borders = { top: border, bottom: border, left: border, right: border };
  return new Table({
    width: { size: width * cols, type: WidthType.DXA },
    columnWidths: Array(cols).fill(width),
    rows: body.map((c, i) => new TableRow({
      tableHeader: i === 0,
      children: Array.from({ length: cols }, (_, j) => new TableCell({
        width: { size: width, type: WidthType.DXA },
        borders,
        margins: { top: 40, bottom: 40, left: 80, right: 80 },
        children: [new Paragraph({
          spacing: { line: 240, before: 0, after: 0 },
          children: runs(c[j] || '', i === 0 ? { size: TABLE_SIZE, bold: true } : { size: TABLE_SIZE }),
        })],
      })),
    })),
  });
}

const children = [];
let inBib = false, olInstance = 0, prevWasOl = false, afterImage = false, placeholders = 0, tableRows = [];

const flushTable = () => {
  if (!tableRows.length) return;
  children.push(buildTable(tableRows));
  children.push(new Paragraph({ children: [] })); // space after the table
  tableRows = [];
};

for (const raw of lines) {
  const s = raw.trimEnd();
  if (s.startsWith('|')) { tableRows.push(s); placeholders += (s.match(/\[[^\]]+\]/g) || []).length; continue; }
  flushTable();
  if (!s) continue;
  if (!inBib && !s.startsWith('![[')) placeholders += (s.match(/\[[^\]]+\]/g) || []).length;
  let m;
  if ((m = s.match(/^!\[\[([^\]|]+)\|(\d+)\]\]$/))) {
    const data = fs.readFileSync(path.join(__dirname, '..', 'attachments', m[1]));
    const w = +m[2]; // a PNG stores its width and height at bytes 16 and 20
    children.push(new Paragraph({
      keepNext: true, alignment: AlignmentType.CENTER, spacing: { line: 240 },
      children: [new ImageRun({ type: 'png', data, transformation: { width: w, height: Math.round(w * data.readUInt32BE(20) / data.readUInt32BE(16)) } })],
    }));
    afterImage = true;
    continue;
  }
  if (afterImage) {
    afterImage = false;
    children.push(new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ text: s.replace(/^\*|\*$/g, '') })] }));
    continue;
  }
  if ((m = s.match(/^(#{1,4})\s+(.*)$/))) {
    const level = m[1].length, title = m[2];
    inBib = title.toUpperCase() === 'BIBLIOGRAPHY';
    prevWasOl = false;
    if (chapterIII && level === 1) {
      children.push(new Paragraph({ keepNext: true, alignment: AlignmentType.CENTER, children: [new TextRun({ text: title, bold: true })] }));
      continue;
    }
    const heading = chapterIII ? [HeadingLevel.HEADING_1, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3][level - 2] : level === 1 ? HeadingLevel.HEADING_1 : level === 2 ? HeadingLevel.HEADING_2 : HeadingLevel.HEADING_3;
    children.push(new Paragraph({
      heading,
      alignment: level === 1 || inBib ? AlignmentType.CENTER : AlignmentType.LEFT,
      children: [new TextRun({ text: title })],
    }));
    continue;
  }
  if ((m = s.match(/^(\d+)\.\s+(.*)$/))) {
    if (!prevWasOl) olInstance += 1;
    prevWasOl = true;
    children.push(new Paragraph({
      numbering: { reference: 'numbers', level: 0, instance: olInstance },
      alignment: AlignmentType.JUSTIFIED,
      children: runs(m[2]),
    }));
    continue;
  }
  prevWasOl = false;
  if ((m = s.match(/^-\s+(.*)$/))) {
    children.push(new Paragraph({
      numbering: { reference: 'bullets', level: 0 },
      alignment: AlignmentType.JUSTIFIED,
      children: runs(m[1]),
    }));
    continue;
  }
  if (inBib && !s.startsWith('This section')) {
    children.push(new Paragraph({ indent: { left: 720, hanging: 720 }, children: runs(s, {}, true) }));
    continue;
  }
  children.push(new Paragraph({ alignment: AlignmentType.JUSTIFIED, indent: { firstLine: 720 }, children: runs(s) }));
}
flushTable();

const headingRun = { font: FONT, size: SIZE, bold: true, color: '000000' };
const doc = new Document({
  creator: 'DIVIRUSH Capstone',
  styles: {
    default: {
      document: { run: { font: FONT, size: SIZE }, paragraph: { spacing: { line: LINE, before: 0, after: AFTER } } },
      heading1: { run: { ...headingRun }, paragraph: { spacing: { line: LINE, before: 0, after: AFTER }, keepNext: true, outlineLevel: 0 } },
      heading2: { run: { ...headingRun }, paragraph: { spacing: { line: LINE, before: chapterIII ? 0 : 240, after: AFTER }, keepNext: true, outlineLevel: 1 } },
      heading3: { run: { ...headingRun, italics: true }, paragraph: { spacing: { line: LINE, before: chapterIII ? 0 : 240, after: AFTER }, keepNext: true, outlineLevel: 2 } },
    },
  },
  numbering: {
    config: [
      { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
      { reference: 'numbers', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
    ],
  },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 }, // US Letter
        margin: { top: 1440, right: 1440, bottom: 1440, left: 2160 }, // 1.5 in left (D-005)
      },
    },
    footers: {
      default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { line: 240, after: 0 }, children: [new TextRun({ children: [PageNumber.CURRENT] })] })] }),
    },
    children,
  }],
});

(async () => {
  // Rebuild the ZIP without folder entries: Word has refused files that contain them.
  const zip = await JSZip.loadAsync(await Packer.toBuffer(doc));
  const clean = new JSZip();
  for (const [name, entry] of Object.entries(zip.files)) {
    if (!entry.dir) clean.file(name, await entry.async('nodebuffer'), { createFolders: false });
  }
  fs.writeFileSync(out, await clean.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' }));
  console.log(`status: success\nsummary: ${children.length} paragraphs, ${placeholders} placeholders -> ${path.resolve(out)}`);
  if (placeholders) console.log('next_actions: fill the yellow [placeholders] before submission');
})().catch((err) => {
  console.error(`status: error\nsummary: ${err.message}\nnext_actions: close the .docx if it is open in Word, then run again`);
  process.exit(1);
});
