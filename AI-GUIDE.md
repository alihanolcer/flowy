# AI-GUIDE · Flowy'yi değiştirecek yapay zekâ için harita

> **Kullanıcıya not:** Bu dosyayı `index.html` ile birlikte yapay zekâ asistanına ver. Sen okumak zorunda değilsin. 🙂
>
> **To the AI assistant:** The user wants to change Flowy. This file explains how the app is built so you can make the change safely. Read it before you edit `index.html`.

## 1. What Flowy is

A single-file study timer (`index.html`, about 550 KB, of which about 33 KB is the embedded font; translations other than Turkish and English live in `lang/`). It contains plain HTML, CSS and vanilla JavaScript. There are no build steps, no frameworks and no external libraries. It counts **up**, suggests a break proportional to the focus time, tracks daily and weekly minute targets per task, and keeps a log.

## 2. Ground rules (please follow)

1. **Return one complete `index.html`.** Keep it single-file and dependency-free unless the user asks otherwise.
2. **Keep the license header** (the GPL-3.0 comment at the top of the file) and the **About section** (`id="s-about"`). If you add meaningful work, you may add a line to the comment such as `Modified by <name>, <year>: <what>`.
3. **Never delete user data.** Data lives in `localStorage` under the key `akis.v1` (historical name, do not rename it). If you change the data shape, add a migration in `fix()` or `migrate()` so old data still loads.
4. **Every visible text goes through the dictionary** `L` (see section 4). Add both Turkish and English.
5. **No tracking, no analytics, no network calls** unless the user explicitly asks.
6. Write steps for people who are not good with computers: say where a button is and what it looks like ("a small laptop icon with an arrow pointing down, at the right end of the address bar"), not just its name ("the install icon").
7. Keep the UI minimal. The author prefers icons with small "i" tooltips over long on-screen text.
8. After editing, tell the user in 2–3 plain sentences what changed and how to test it.
9. **No fixed rules without asking.** If you need a number or rule (a limit, a threshold, a cap, a default), make it adjustable: add it to `KDEF`/`KLIM` (it then appears under Very detailed settings) and, if it is something people often want to change, also next to where the rule is explained. Otherwise ask Alihan first.
10. **Write texts in the spirit of Nonviolent Communication (Rosenberg).** Describe what happened instead of judging it ("That passphrase didn’t unlock it", not "Wrong passphrase"). Ask instead of ordering, and give the reason for a warning ("Please don’t paste the secret key: whoever has it can reach everything on your server"). No praise or blame, no streaks or pressure. Don’t tell people what they feel. In Turkish always use the formal “siz”.
11. **Run `node tools/csp.mjs` after every change to `index.html`** (see 5d), then `node tools/l10n.mjs export` if you changed texts. Easier: `git config core.hooksPath tools/hooks` once (or `npm run hooks`), and the pre-commit hook does both. `node tools/check.mjs` (`npm run check`) runs every quick check; CI runs it too.
12. **Security review comes last.** When a session both changes Flowy and reviews its security, make every other change first (fixes, speed, new features) and do the security review at the end, on the final code, so it also covers what the session itself added (Alihan's rule).
13. **Releasing:** `node tools/release.mjs 2026.12.18a "Türkçe not" "English note"` sets `APP_VER`, writes `version.json`, refreshes the CSP hash and `lang/en.json`, and saves `versions/<version>.html`. Add the CHANGELOG entry, run the checks, commit, push. Security fixes need a release: without a new version, devices that already opened Flowy keep the cached old one.

## 3. File map

| Where | What |
|---|---|
| Top `<!-- ... -->` | License header (keep) |
| `manifest.webmanifest`, `sw.js`, icons | Install-to-home-screen and offline cache for the hosted copy (GitHub Pages). Bump the cache name in `sw.js` when you change file names. |
| `<style>` | All CSS. Themes are `html[data-skin=...]` blocks with variables: `--bg`, `--card`, `--ink`, `--acc`, `--sup`, `--line`, `--deco`. Colors use `light-dark(light, dark)`. |
| `<header>` / `<nav>` | Logo and the 5 tabs: Sayaç (Timer, `#simdi`), Plan, Ölçer (Progress, `#kayit`), Ekstra (Extras, `#ekstra`), Ayarlar (Settings, `#ayar`). Hash names are kept from older versions. |
| `#v-simdi` | Timer screen: big ring, start/stop, task picker, "park" field, today panel |
| `#v-plan` | Today's plan (per-task minute targets for today) and the task list (`#s-tasks`: add, rename, color, hide, delete) |
| `#v-duzen` | Week layout (same Plan tab, "Hafta" toggle): weekday template, donut chart, courses with ECTS |
| `#v-kayit` | Log: KPIs, per-task bars, last 14 days, insights, session table, manual add/remove, report export |
| `#v-ekstra` | Extras: difficulty, layout, very detailed settings, shortcuts, research |
| `#v-ayar` | Settings: look, breaks, notifications, accessibility, my data, install as an app (`#s-dev`), about. Both use an icon sub-nav (`data-sec`, `data-ico`) |
| `/* texts */` | `const L = { key: ['Türkçe', 'English'] }` and `t(key)` |
| `/* state */` | `fresh()`, default tasks `DEF`, `fix()`, `migrate()`, `save()`, helpers like `targetOn()`, `focusOn()`, `breakFor()` |
| `/* sound & signals */` | `chime()` (WebAudio tones) and `signal()` (sound, banner, notification, vibration per event; settings in `S.settings.sig`) |
| `/* look */` | Theme decorations `DECO`, theme list `SKINS`, `applySkin()`, custom-color theme |
| `/* views */` | `render*()` functions for each screen, `barHTML()` for progress bars |
| `/* phone */`, `/* mac app */` | iPhone Shortcut helper, desktop app hooks (only active inside Claude) |
| `/* independent sync (Supabase) */` | Used outside Claude. There is no shared server and no built-in server address: `SB_URL` / `SB_KEY` come only from what the person enters (stored in `localStorage` as `flowy.sbcfg`) or from a device link that carries their own server. Never add a default server, never ask for a secret / service_role key (table `flowy_docs`, SQL in `SUPABASE.md`). `sbDb()` mimics the small database interface the sync code expects. |
| `/* e2e */`, `/* sync */` | Optional end-to-end encryption (AES-GCM, key from a passphrase via PBKDF2) and the sync logic. Works with Claude's database or with Supabase. |
| `/* export / import */` | JSON/CSV backup and import |
| `report()`, `repOpt()` | Customizable report (sections, task filter, txt / Markdown / CSV), options in `S.settings.rep` |
| `/* layout */` | `LAY` registry: show/hide/reorder tabs and blocks (`S.settings.layout`). `ADV` list: items that can be hidden with "Advanced settings" (`S.settings.adv`; `fix()` currently turns it on for everyone) |
| `/* events */` | One delegated click handler: buttons use `data-act="name"` and are handled in a long `if / else if` chain. Some functions (`startRun`, `stopRun`, `pauseRun`) are wrapped later by the room code: search for `startRun=(f=>` before changing them |

## 4. How to do common changes

**Add a text:** add `myKey:['Türkçe metin','English text']` to `L`, then use `t('myKey')` in JS or `data-l10n="myKey"` on an element. There are also `data-l10n-ph` (placeholder), `data-l10n-aria` and `data-l10n-tip` (tooltip).

**Change default tasks:** edit `DEF = [['Name', minutesPerDay], ...]`. The weekly plan in `migrate()` refers to tasks by name (`PL`, `CO`), so update those names too, or remove the entries. Defaults only apply to a fresh start. Existing users keep their own tasks.

**Add a theme:** add a CSS block `html[data-skin=myskin]{...variables...}`, an SVG in `DECO.myskin`, and `['myskin','<css gradient for the preview card>']` in `SKINS`. Add its name to `L`.

**Add a button:** `<button data-act="doThing">...</button>`, then in the events handler add `else if(d.act==='doThing') doThing();`.

**Carry-over (Difficulty):** `S.settings.carry` is `off`, `spread` or `story`. `creditOn(id, day)` computes the credit from earlier days in the same week (max half a day's target); `tEff()` is the target minus credit. `S.settings.carryOff` lists days where the user switched credit off.

**Change the break rule:** see `breakFor(minutes)` and the settings `rule` (`table` = research-based table, `ratio` = focus ÷ N, `manual` = fixed minutes).

**Add a setting:** add a default in `fresh().settings`, a control in the Settings section, read and save it like the neighbors do (`S.settings.x = ...; save(true)`).

## 5. Data shape (`S`)

```js
{
  tasks:    [{ id, name, target, color, off, course?, ects?, cls?: {weekday: minutes}, expH? }],
  settings: { rule, ratio, manual, longMode, longMin, askStep, askRate, wake, skin, lang, mode, workdays: [1..5], custom: {...}, sig: {...} },
  plans:    { 'YYYY-MM-DD': { taskId: minutes } },        // today's overrides
  week:     { start, end, lunch, admin, days: { 1..7: { p: {taskId: min}, e: {taskId: min} } } }, // p = daytime, e = evening
  sessions: [{ id, task, start, end, focus, ints: [...], rating, note, did, next, step, adj?, manual? }], // times in ms
  parked:   [ ... ],  run: {...}|null,  brk: {...}|null,  updated, liveAt, wAt   // wAt: time of the last local write, used to merge tabs
}
```

`focus` is milliseconds of focused time (pauses removed). Sessions with `adj` are manual +/- corrections.

## 5b. Newer parts

- **Blocks** (`BLX`): items the person can add to the main screen from Extra → Blocks. A block is either a layout id hidden or shown through `S.settings.layout.hid`, or a setting (`set:`). New users start with only the timer and today's list. `suggPick()` offers one hidden block now and then after a session; `S.settings.sugg` remembers what was declined.
- **Accessibility** (`applyA11y()`): `fs` (text size %), `font` (`lexend` | `atk` | `sys`), `lh`, `hc`, `rm`, `noGoal`. Screen reader announcements go through `say()` into the `#sr` live region. Goal-free mode routes every target shown on screen through `tView()` / `eView()`.
- **Translating**: see `TRANSLATING.md`. Never read `index.html` to translate: run `node tools/l10n.mjs todo <codes>` for the missing texts only, then `merge`. `lang/en.json` is generated from `L` with `export` (the app doesn't load it; Turkish has no file in `lang/`); run `export` after changing texts in `L`. An empty string in a language file counts as missing.
- **Languages**: `L` holds Turkish and English. Other languages live in `lang/<code>.json` with the keys from `L`; missing keys fall back to English. Placeholders are `{0}`, `{1}`; a key ending in `N` is the variant without a target. Right-to-left codes are in `RTL`.
- **Safety net**: `snap()` writes a daily snapshot to IndexedDB (`flowy` → `snaps`, last 14 days). Restoring goes through `importJson()`, which only adds and never deletes. If `localStorage` can't be parsed, the raw text is kept under `akis.broken.<time>` and the newest snapshot is loaded. If writing `localStorage` fails (storage full), `qFull()` shows a message once and every save also writes the snapshot (at most every 5 s); on the next start a snapshot newer than `localStorage` is merged back with `tabMerge()`.
- **Updates**: `APP_VER` in `index.html` and `version.json` in the repo. `sw.js` serves from its cache and only refreshes when the page sends `update`; it downloads every file first and swaps the cache only when all arrived, otherwise it answers `failed` and the old copy stays (`updFail`). Each release also goes into `versions/<APP_VER>.html`.
- **Needs and feelings** (`NV`): optional; stored on a session as `nvc: {need, feel, met, unmet, why}`.
- **Several tabs**: a `storage` event listener calls `tabMerge()`. `save()` also writes `akis.w` (the time of the last write) and only reads and parses the whole `akis.v1` when another tab wrote later. Sessions are merged by `id`, and for the running block the newer `liveAt` wins. Never write `S` to `localStorage` outside `save()`.
- **Default task names**: `defNames()` / `renameDefaults()` switch untouched default task names (ids `t0`…`t4`, or setup names from `obN_*`) when the language changes. Renamed tasks are never touched.
- **Numbers**: use `pct(x)` for percentages (it writes "%25" in Turkish, "25%" in English), `fmtHM()` for durations, `nf1()` for one decimal.
- **Ring**: `ringCap(kind, percent)` writes the line under the ring and the ring's `aria-label` (`goal`, `hour`, `brk`, `none`).
- **Release steps**: change `APP_VER` and `version.json` once at the end, copy `index.html` to `versions/<APP_VER>.html`, add a section to `CHANGELOG.md`. Group many commits into one release.

## 5c. Added in 2026.12.16t

- **Progress blocks.** `renderCrsProg()` (Courses: this week vs expected, and total) and `renderTime()` (last 12 weeks + month calendar, `MONO` = month offset) run at the start of `renderLog()`. Sessions list shows `SLIM` rows (10, +20 per "show more").
- **Plan / courses.** `#wtot` is a grid list (plan bar, expected line from `expW(x)`, `wfill` action spreads the missing minutes over workdays, undoable). Course cards in `#crows` reuse the `data-ce` / `data-cc` / `data-ch` change handlers. `uncourse` only clears `x.course`, it never deletes the task.
- **Folding.** `SEC_OPEN` lists sections that start open; the person's choice is kept in `S.settings.secOpen`. Progress headings are `.mh[data-mh]` and fold the block right after them.
- **Themes.** Each skin can have a one-line description `skD_<skin>` shown in `#skq` (`gunayQ` and `ejderQ` for the two with quotes/credits). The Dragons skin (`ejder`) loads ink layers from `art/ejder/*.webp` through SVG masks filled with `var(--ink)`, `var(--acc)` or `var(--sup)`, so they follow light/dark. The service worker caches them on first use. Keep new art public domain and credit it in the caption and README.
- **Theme art.** `DECO[skin]` is an 800×520 SVG whose content sits in one `<g class="sx">`. `fitDeco()` wraps it in `g.art`. On wide screens it is drawn once with `slice`. On tall screens (phones) it builds one full-screen SVG: the top part (y < split, 230 by default, 175 for `gokkusagi`, 300 for `ejder`) right under the header, the bottom part at the bottom, and `MID[skin](y0,y1)` fills the space between (and under the header). Motion classes only move with `html.anim`: `a-fl` float, `a-tw` twinkle, `a-dr` drift, `a-ri` rise, `a-fa` falling leaf, `a-sw` sway, `a-fk` flicker, `a-sp` spin, `a-sh` shooting star, `a-ds` flowing dashes, `a-fp` wing flap, `a-bt` heartbeat, `a-gr` grow, `a-pw` paw trail; `--i` staggers them, `--d` sets the duration. `.gl` shapes show only with Glow. Helpers: `dS` sparkle, `dCloud`, `dHeart`, `dLeaf`, `dFire` (flame with optional face), `dPine`, `dBird`, `dFly`, `dFish`. Reduced motion stops everything.
- **Quieter timer.** The idle tip shows only for the first 3 blocks; the ring caption is visible only when the ring is not a goal ring (it is always in the SVG `aria-label`); the Later panel hides while empty.
- **Tests.** `tests/regression.py` (20 checks) — run it before every release.
- **Settings search.** `/* settings search */` block before `tagLayout()`: `#setq` searches headings, `h3`, `label`, table headers, notification rows and theme cards in `#v-ayar` and `#v-ekstra` (not `#ultrabox`, which has its own search). Results go to `#setres`; `go()` switches to Extras if needed, opens the folded section and focuses the control. New settings are found automatically as long as they sit in a `label` or `h3`.

## 5d. Added in 2026.12.16zi

- **Task cards** (`#tcards`, `renderCards()`, `cardOrder()`): pinned (`x.pin`) first, then tasks with a goal today (`tView>0`, highlighted until reached), then the rest. `x.hideNow` hides a task in the timer only. Order is the order of `S.tasks` (`tcOrder()`). The hidden `<select id="task">` is still the source of the chosen task.
- **Security:** a `<meta>` Content-Security-Policy allows network requests only to `*.supabase.co`; add any new host there.
- **CSP script hash (required after every edit of `index.html`):** `script-src` lists the SHA-256 of the inline script instead of `'unsafe-inline'`, so injected scripts and inline handlers (`onerror=`, `onclick=`) never run. After changing `index.html`, run `node tools/csp.mjs`; if you forget, the page shows nothing. CI runs `node tools/csp.mjs --check`, and `tests/regression.py` has one check under the real CSP. Never add inline event handlers or `javascript:` links; use `data-act` and the shared click handler.
- **Old versions are not published:** `_config.yml` excludes `versions/`, `tests/` and `tools/` from GitHub Pages. An old version on the same address would share `localStorage` and IndexedDB (records, sign-in, encryption key) without today's fixes. Never link to `versions/*.html` on the site.
- **Translations are untrusted:** `cleanLx()` drops any language-file text that isn't a string or adds `<`/`>` the English text doesn't have; `tools/check.mjs` fails on such files.
- **Email-link sign-in** (`sbFromLink`) signs in without asking only when this device started that email flow (`flowy.sbwait`, set by sign-up and password reset, 7 days); otherwise it shows the account and asks (`FL`). Signing out also calls `/auth/v1/logout`.
- **Framed by another site:** Flowy shows only an "open in its own tab" screen (`#framed`), except inside Claude (`HASCLAUDE()`).
- **Rooms without the encryption secret** (very old links) are not joined (`rmOld`). New encryption passphrases need `K('pwMin')` characters (12).
- **Untrusted data:** everything from a backup file, the sync server or another device goes through `safeJ()` and the `clean*()` helpers (`cleanSess`, `cleanTasks`, `cleanPlans`, `cleanRun`, `cleanSet`): no prototype keys, capped sizes, ids without `/`, quotes or `<>&`, colours only as `#hex`; course fields (`ects`, `clsW`, `expH`, `cls`) only as numbers, the week plan through `cleanWeek()`; `cleanSet()` also checks own texts (`txt`: known keys, no `<`/`>`), numbers (`k`: inside `KLIM`) and shortcut keys. `K()` always clamps to `KLIM`, and `t()` ignores an own text with markup the original doesn't have, because many `t()` results go into `innerHTML` unescaped. Use them for any new input path. A `#cihaz` link only connects after the person confirms the server (`DJ`). The encryption key lives in IndexedDB (`flowy-key`) as a non-extractable CryptoKey; never write it to `localStorage`. Data from study rooms is untrusted: whitelist and escape every field.

## 5e. Research-based features (2026.12.17b)

Background and sources: `docs/arastirma-odak-mola-planlama.md` (feature table, items 1–10). Items 2, 4, 6 and 7 are built:

- **If-then line** (`#ifbox`/`#ifthen` in `#stepbox`, off by default, turned on with `askIf` in Settings → Breaks → When starting; `#stepbox` shows when `askStep` or `askIf` is on): saved as `S.run.ift` and then `s.ift`, shown in `#runstep` and in the log.
- **Long break suggestion:** `sinceRest()` adds up today's focus since the last gap of `K('longGap')` minutes. At `K('longAfter')` or more, `stopRun` raises `brkMin` to `K('longBrk')` (capped by `brkMax`), and the end panel shows `longSug`.
- **Reflection and result:** `#endlearn` and `#endres` in the end panel, saved as `s.learn` and `s.res` (keys removed when empty). They show in the log row, the report (with "what I did") and the CSV notes.
- **Pomodoro preset** (`pomo-on`/`pomo-off` in Settings → Breaks): only rewrites `rule`, `manual`, `longMode`, `longMin`. No separate mode exists.
- **Short-break floor:** in the ratio rule, blocks of `K('brkFloorAt')` minutes or more get at least `K('brkFloor')` minutes (0 turns it off).
- **Tiredness** (`askTired`, default on): `[data-tired]` in the end panel saves `s.tired`; 4 or 5 raises the break from `BRK0` (the suggestion before tiredness) by `K('tiredUp')`% per step via `tiredBrk()`.
- **Mini WOOP** (`#woop` in Plan → Today): `S.settings.woop={d,w,o,b,p}`, today only (`woopToday()`); the plan line shows in `#runstep`.
- **Room goal:** `rOpt().goal` (80 chars) travels in `hi`, whitelisted and escaped like the other fields.
- **Week share** (`wkshare`): `weekText()` builds a Monday-to-today report with only sum, tasks and plan, then restores the report options; uses `navigator.share`, else copies.
- **CSV:** both exports have if-then, learned, result and tiredness columns; the import reads them back.
- **Own history in Plan → Today:** `planHist(id)` = done ÷ planned over the 28 days before today, only with 3 or more planned days. Shown under the task name with `histPct`/`histTip`.

## 6. Compatibility and size

- A generated block between `/*compat:light-dark*/` and `/*/compat*/` gives older browsers (before 2024) the same colors without `light-dark()`. If you change theme colors, update that block too (or regenerate it from the `light-dark()` rules).
- The Lexend font is embedded and subset to the characters Flowy uses (about 25 KB). Characters outside the subset fall back to the system font.
- `focusOn()` reads from a per-day cache that rebuilds after each `save()`. Always call `save()` after changing `S.sessions`.

## 7. Testing checklist

- Open the file in a browser, start and stop a block, check the break suggestion.
- Switch language (Settings → Look) and check that your new texts appear in Turkish and English. Try one right-to-left language (Arabic) too.
- Turn on a few accessibility settings and check that nothing overlaps at 150% text size.
- Reload the page: data should still be there.
- Try both light and dark mode.
- Open it in two tabs, start a block in one and press +5 in the other, reload both: both changes should stay.
- Phone width (390 px) with a very long task name and at 150% text size: nothing should be wider than the screen.

## Dil (Türkçe metinler)
- Emir kipi kullanmayın (“yazın”, “basın”, “seçin”). Yerine “yazabilirsiniz”, “basabilirsiniz” gibi seçenek sunan biçim. Düğme etiketleri kısa ve tekil kalır (“Görev ekle”, “Dene”).
- Alan etiketlerine “(isteğe bağlı)” yazılmaz; Flowy'de her şey isteğe bağlıdır ve bu rehberin başında bir kez söylenir.
