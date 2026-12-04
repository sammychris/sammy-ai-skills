# Style Family Library

This library preserves the useful visual fingerprints from the former Anime Director and makes them available to the broader **Style Director**.

## Critical rule

A **style family is evidence, not a complete movie grammar**.

The entries below primarily document visual/surface traits: line/edge treatment, shading, face/form treatment, color, texture, detail density, whole-frame rendering, and prompt phrasing. They do **not** automatically dictate camera movement, blocking, performance, timing, or editorial rhythm.

Only attach a motion/camera/timing rule to a style family when one of these is true:
1. it is visibly supported by an approved motion/video reference;
2. it is documented by authoritative production research;
3. it has been explicitly chosen and locked for the project.

The Style Director combines the chosen **style-family evidence** with a **project-specific cinematic grammar** to create the full PROJECT STYLE LOCK.

### Matching signals
- line / edge behavior
- shading / value structure
- face and form treatment
- color / palette behavior
- texture / grain / surface treatment
- detail density / focal hierarchy

### Prompt rule
Technique words beat vague labels. Keep model-facing render blocks concrete, observable, and reusable. Avoid adding film/studio names when the same look can be described directly through technique.

---

## 1. Modern Digital Glow
**Feel:** glossy, high-budget movie anime; glowing effects, heavy digital compositing.
**Fingerprint:**
- Line: clean, thin, controlled
- Shading: soft gradient + rim light, layered digital glow
- Eyes/face: large reflective eyes, smooth rendered skin
- Color: rich and saturated, strong light blooms
- Texture: clean digital, lens flares, depth-of-field blur
- Density: high detail, polished

**EN render block:**
"modern theatrical animation style, clean thin linework, soft gradient cel shading with rim lighting and digital glow, large reflective eyes, richly saturated color, volumetric light bloom, shallow depth of field, polished high-budget compositing"

**ZH render block:**
"现代剧场版动画风格，干净细腻线条，柔和渐变赛璐璐上色配边缘光与数码辉光，大而有反光的眼睛，色彩浓郁饱和，体积光晕染，浅景深，高制作精度合成"

**Whole frame:** characters glow-lit and glossy; backgrounds detailed and atmospheric with light haze; effects (fire, energy) bright, layered, bloom-heavy.
**Midjourney tail:** `--style raw` + a glossy-anime `--sref`; push `--stylize 250`.

---

## 2. Flat Cel TV
**Feel:** modern broadcast shonen; clean and bright, simpler than theatrical.
**Fingerprint:**
- Line: clean, even-weight black outlines
- Shading: flat cel, hard-edged shadow shapes, minimal gradient
- Eyes/face: large expressive eyes, simplified planes
- Color: bright, primary-leaning, high readability
- Texture: clean digital, no grain
- Density: moderate, simplified backgrounds

**EN render block:**
"modern TV animation style, clean even black outlines, flat cel shading with hard-edged shadow shapes, bright saturated colors, large expressive eyes, simplified clean backgrounds, crisp digital finish"

**ZH render block:**
"现代电视动画风格，干净均匀黑色描边，平涂赛璐璐上色配硬边阴影，明亮饱和色彩，大而富表现力的眼睛，简洁干净背景，清晰数码质感"

**Whole frame:** characters flat-cel and bold; backgrounds simplified and clean; effects stylized with flat color shapes and bold outlines.
**Midjourney tail:** clean-anime `--sref`; `--stylize 150`.

---

## 3. Gritty 90s OVA
**Feel:** older hand-drawn OVA; moody, rougher, film texture.
**Fingerprint:**
- Line: hand-drawn, slightly uneven, visible
- Shading: airbrushed cel, soft mid-tones
- Eyes/face: sharper, smaller eyes, angular adult faces
- Color: muted, earthy, slightly desaturated
- Texture: visible film grain, analog warmth
- Density: detailed, mature

**EN render block:**
"1990s OVA animation style, hand-drawn uneven linework, airbrushed cel shading with soft mid-tones, muted earthy desaturated palette, sharper angular adult faces, visible film grain and analog texture, moody mature atmosphere"

**ZH render block:**
"九十年代OVA动画风格，手绘不均匀线条，喷绘赛璐璐上色配柔和中间调，低饱和大地色调，更锐利的成熟脸部轮廓，可见胶片颗粒与模拟质感，阴郁成熟氛围"

**Whole frame:** characters hand-drawn and grounded; backgrounds painterly and lived-in; effects practical and grainy, not glowing.
**Midjourney tail:** retro-anime `--sref`; add "film grain, 1990s cel"; `--stylize 200`.

---

## 4. Retro Cel Film
**Feel:** 80s theatrical; dense detail, hand-painted backgrounds.
**Fingerprint:**
- Line: fine inked detail
- Shading: hand-painted cel, limited tones
- Eyes/face: realistic proportions, restrained eyes
- Color: warm, slightly faded film stock
- Texture: heavy cel + paint grain, dust
- Density: very high, ornate

**EN render block:**
"1980s theatrical cel animation style, finely inked detailed linework, hand-painted limited-tone cel shading, realistic restrained facial proportions, warm faded film-stock palette, dense ornate detail, visible cel and paint texture"

**ZH render block:**
"八十年代剧场赛璐璐动画风格，精细墨线细节，手绘有限色调赛璐璐上色，写实克制的面部比例，温暖褪色胶片色调，密集华丽细节，可见赛璐璐与手绘质感"

**Whole frame:** characters realistically proportioned; backgrounds lavish hand-painted matte; effects hand-animated, weighty.
**Midjourney tail:** 80s-anime `--sref`; "hand-painted cel, film stock"; `--stylize 250`.

---

## 5. Soft Painterly
**Feel:** Ghibli-type; gentle, watercolor warmth, naturalistic.
**Fingerprint:**
- Line: soft, light, sometimes lineless
- Shading: gentle painterly blending, soft shadows
- Eyes/face: smaller rounded eyes, warm friendly faces
- Color: natural, earthy, soft pastels
- Texture: watercolor / gouache feel
- Density: rich painted backgrounds, simple characters

**EN render block:**
"soft painterly animation style, light delicate linework, gentle watercolor shading with soft natural shadows, rounded warm faces with smaller eyes, earthy natural pastel palette, lush hand-painted backgrounds, gouache texture"

**ZH render block:**
"柔和绘画感动画风格，轻盈细腻线条，柔和水彩上色配自然阴影，圆润温暖的脸部与较小眼睛，大地自然柔和色调，繁茂手绘背景，水粉质感"

**Whole frame:** characters simple and warm; backgrounds lush, painted, the star of the frame; effects soft and natural (wind, water, light), never neon.
**Midjourney tail:** painterly-anime `--sref`; "watercolor, hand-painted background"; `--stylize 200`.

---

## 6. Dark Seinen
**Feel:** grounded adult drama; muted, heavy, realistic.
**Fingerprint:**
- Line: detailed, sometimes harsh inking
- Shading: realistic cel + heavy shadow, high contrast
- Eyes/face: realistic, small eyes, hard angular features
- Color: desaturated, cold, shadow-heavy
- Texture: clean but grim, sometimes crosshatch
- Density: high, detailed and serious

**EN render block:**
"dark seinen animation style, detailed sharp inking, realistic high-contrast cel shading with heavy shadow, small realistic eyes and hard angular features, desaturated cold shadow-heavy palette, grim grounded detail"

**ZH render block:**
"黑暗青年向动画风格，细致锐利墨线，写实高对比赛璐璐上色配浓重阴影，写实小眼睛与硬朗棱角，低饱和冷调阴影厚重，冷峻写实细节"

**Whole frame:** characters realistic and grim; backgrounds detailed and oppressive; effects raw and weighty (blood, dust, sparks), no glow.
**Midjourney tail:** dark-seinen `--sref`; "high contrast, heavy shadow"; `--stylize 200`.

---

## 7. Moody Digital Drama
**Feel:** KyoAni-type; clean, emotional, beautiful light, slice-of-life.
**Fingerprint:**
- Line: very clean, delicate
- Shading: soft cel + subtle gradient, gentle rim light
- Eyes/face: large detailed glassy eyes, delicate features
- Color: soft naturalistic, golden-hour leaning
- Texture: spotless digital, bokeh
- Density: detailed real-world backgrounds

**EN render block:**
"clean emotional animation style, very delicate linework, soft cel shading with subtle gradients and gentle rim light, large detailed glassy eyes, soft naturalistic golden-hour palette, spotless digital finish with bokeh, detailed real-world backgrounds"

**ZH render block:**
"干净情感系动画风格，极细腻线条，柔和赛璐璐上色配微妙渐变与轻边缘光，大而细致的清澈眼睛，柔和自然黄金时刻色调，无瑕数码质感配虚化背景，写实细致背景"

**Whole frame:** characters delicate and expressive; backgrounds real-world and luminous; effects subtle and light-based (sparkle, lens light), never harsh.
**Midjourney tail:** kyoani-type `--sref`; "soft light, bokeh"; `--stylize 200`.

---

## 8. Neo-Sketch / Painterly Action
**Feel:** modern sakuga action; loose, impressionistic, motion-smeared.
**Fingerprint:**
- Line: loose, energetic, broken
- Shading: painterly, smudged, expressive light
- Eyes/face: simplified in motion, sharp in stills
- Color: bold, high-energy, expressive
- Texture: visible brushwork, smear frames
- Density: variable — simplified for speed

**EN render block:**
"modern sakuga action animation style, loose energetic broken linework, painterly smudged shading with expressive light, bold high-energy color, visible brushwork and motion smears, impressionistic dynamic rendering"

**ZH render block:**
"现代作画系动作动画风格，松动有力断续线条，绘画感涂抹上色配富表现力光线，大胆高能色彩，可见笔触与运动残影，印象派动态渲染"

**Whole frame:** characters fluid and smeared in motion; backgrounds impressionistic and fast; effects expressive, painterly, exaggerated.
**Midjourney tail:** sakuga `--sref`; "painterly, motion blur, brushwork"; `--stylize 300`.

---

## 9. Chibi / Super-Deformed
**Feel:** cute, comedic; tiny bodies, huge heads.
**Fingerprint:**
- Line: clean, bold, rounded
- Shading: simple flat cel
- Eyes/face: enormous eyes, huge head, tiny body (2–3 heads tall)
- Color: bright, candy-like
- Texture: clean, smooth
- Density: low, simplified

**EN render block:**
"chibi super-deformed animation style, clean bold rounded outlines, simple flat cel shading, oversized head and tiny body two-to-three heads tall, enormous expressive eyes, bright candy-colored palette, smooth simple finish"

**ZH render block:**
"Q版二头身动画风格，干净圆润粗线条，简单平涂赛璐璐上色，大头小身二至三头身比例，超大表现力眼睛，明亮糖果色调，光滑简洁质感"

**Whole frame:** characters tiny and round; backgrounds simple and cute; effects cartoonish (sweat drops, sparkles, comic bursts).
**Midjourney tail:** chibi `--sref`; "super deformed, 2 heads tall"; `--stylize 150`.

---

## 10. Clean Webtoon / Manhwa Color
**Feel:** Korean webtoon; crisp digital color, semi-realistic, vertical-comic polish.
**Fingerprint:**
- Line: clean digital, thin and confident
- Shading: smooth soft-cel + gentle gradients, glossy
- Eyes/face: semi-realistic, attractive, refined
- Color: clean, cool-leaning, polished
- Texture: spotless digital, soft glow
- Density: refined, character-focused

**EN render block:**
"clean webtoon manhwa style, confident thin digital linework, smooth soft-cel shading with gentle glossy gradients, semi-realistic refined attractive faces, clean cool polished palette, spotless digital finish with soft glow"

**ZH render block:**
"干净韩漫风格，自信纤细数码线条，平滑柔和赛璐璐上色配轻盈光泽渐变，半写实精致俊美脸部，干净冷调精致色彩，无瑕数码质感配柔光"

**Whole frame:** characters refined and glossy; backgrounds clean digital; effects smooth and polished.
**Midjourney tail:** webtoon `--sref`; "manhwa, clean digital color"; `--stylize 200`.

---

## 11. Manga Print
**Feel:** black-and-white Japanese comic page; inked, screentone shading, no color. A still print look, not a moving-animation look — lock this when you want the frame to read like a manga panel.
**Fingerprint:**
- Line: bold confident black ink, varied weight, hatching for shadow
- Shading: screentone dot patterns and crosshatch instead of color; pure black + white + grey dots
- Eyes/face: expressive inked eyes, clean planes, speed/emotion lines
- Color: none — monochrome black and white only
- Texture: paper feel, screentone grain, halftone dots
- Density: high line detail, dramatic black/white contrast

**EN render block:**
"black and white manga print style, bold confident ink linework with varied weight, screentone dot shading and crosshatching instead of color, pure monochrome black white and grey halftone, expressive inked faces with emotion and speed lines, high-contrast comic-page panel look, paper texture"

**ZH render block:**
"黑白漫画印刷风格，粗细变化分明的自信墨线，用网点与交叉排线代替颜色上色，纯黑白灰半调网点，富表现力的墨绘脸部配情绪线与速度线，高对比漫画分镜质感，纸张纹理"

**Whole frame:** characters inked with screentone shadow; backgrounds inked line-art with tone or speed lines; effects drawn as ink bursts, motion lines, and tone — never colored, never glowing.
**Midjourney tail:** manga `--sref`; "black and white manga, screentone, ink"; `--stylize 150`. Always include "monochrome, black and white" so it doesn't render in color.

---

## 12. Painterly 3D-CG (HOUSE STYLE)
**Feel:** the house signature — premium, weighty, cinematic; illustrated realism with real 3D depth. SOFT DEFAULT for weighty story content (sacrifice, power, war, awe, big grief); yields to a better-fitting look when the emotion clearly calls for it (soft painterly for tender, chibi for humor, dark seinen for grim). Always name the pick and say why.
**Fingerprint:**
- Line: no hard ink outlines — forms defined by paint and light over 3D geometry
- Shading: rich painterly shading, soft global illumination, filmic lighting
- Eyes/face: semi-realistic proportions, emotional facial animation, feature-film expressiveness
- Color: cinematic filmic grading, controlled saturation, realistic materials without photorealism
- Texture: hand-painted textures with visible brushstroke detail + subtle film grain
- Density: high-end animated feature film detail

**EN render block:**
"painterly 3D-CG animated realism, stylized three-dimensional forms with hand-painted surface variation, controlled visible brush texture, semi-realistic proportions, rich painterly value modelling, cinematic directional lighting, soft but structured global illumination, subtle film grain, realistic material response without photorealism, expressive facial animation, high-end animated feature finish"

**ZH render block:**
"绘画感3D-CG动画写实，风格化三维形体配手绘表面变化，受控的可见笔触，半写实比例，丰富的绘画式明暗塑形，电影感方向性光线，柔和但有结构的全局照明，细腻胶片颗粒，可信材质响应但不追求照片级真实，细腻的面部情感表演，高端动画长片质感"

**Whole frame:** characters are stylized 3D models with hand-painted surfaces and expressive faces; backgrounds painterly and cinematic under the same soft global illumination; effects (fire, smoke, energy) carry the same brushstroke texture and film grain — never a photoreal sim layer.
**Midjourney tail:** use the approved project `--sref` / style reference when available; technique words only: "painterly 3D-CG, hand-painted surface variation, painterly value modelling, film grain". Keep stylization moderate enough to preserve character identity.
**Production note:** this block is the **visual/surface family** for the house look. It is not by itself a complete camera/motion grammar. The project Style Lock must add the approved cinematography, staging, motion, timing, lighting-behavior and FX rules before downstream directing.

---

## 13. Comic-Print (Spider-Verse type)
**Feel:** a printed comic page brought to life — kinetic, punchy, graphic. The pick for defiant, high-energy, attitude-forward beats (per x-viral-idea-engine's emotion map). The Curve mascot's style.
**Fingerprint:**
- Line: bold hand-drawn comic ink linework and hatching over stylized 3D forms
- Shading: hard cel shading with Ben-Day halftone dot shadows instead of smooth gradients
- Eyes/face: graphic, expressive comic-illustration features
- Color: saturated CMYK-forward palette; misregistered offset-print color fringes (chromatic aberration) standing in for depth of field
- Texture: visible halftone dots, screentone, printed-paper grain
- Density: high graphic density; onomatopoeia graphics and panel elements allowed as deliberate accents, never default

**EN render block:**
"comic-print animation style, bold hand-drawn ink linework over stylized 3D forms, hard cel shading with Ben-Day halftone dot shadows, CMYK offset-print misregistration and chromatic aberration for depth, saturated graphic palette, visible screentone and printed-paper texture, kinetic smear frames, illustrative 2.5D CG, a printed comic page in motion"

**ZH render block:**
"漫画印刷风动画，风格化3D形体上覆盖粗犷手绘墨线，硬边赛璐璐上色配本戴点网点阴影，CMYK胶印套色错位与色差代替景深，高饱和图形化配色，可见网点与印刷纸张质感，动势拖影帧，插画式2.5D CG，一页动起来的印刷漫画"

**Whole frame:** characters inked and cel-shaded with halftone shadows; backgrounds graphic, with halftone skies and offset-print fringes on anything defocused; effects render as comic graphics (impact flashes, speed lines, optional onomatopoeia) in the same print language — never photoreal sims.
**Midjourney tail:** technique words only — "Ben-Day dots, halftone, CMYK offset, chromatic aberration, comic ink lines"; NEVER the film name (copyrighted output + weaker control); `--stylize 250`.
**Production evidence:** Sony Imageworks documented stepped animation/on-twos, graphic pose clarity, nontraditional focus/blur treatment, speed lines/smears, and stylized hand-drawn FX as part of the Spider-Verse production language. In AI video, reproduce those behaviors through supported motion references or concise technique instructions; do not blindly request mixed frame rates if the target model turns them into accidental stutter.

---

## 14. AAA Concept Semi-Real (clean plane-painting)
**Feel:** a AAA game concept painting in motion — clean, sophisticated, readable; the polish of Riot/Arcane concept art applied to full scenes. Calmer and cleaner than the house style: where #12 is emotional and textured, #14 is composed and controlled. Pick it when a scene should feel designed rather than felt — sleek tech, showcase moments, elegant world-building beats.
**Fingerprint:**
- Line: no ink outlines — painted edges only; hard edges on machinery, soft on skin and fabric
- Shading: large smooth value planes ("plane painting"), soft studio-like fill, low-contrast shadows
- Eyes/face: anime-influenced but realistically proportioned — slightly larger eyes, simplified nose, smooth skin, clean jaw
- Color: muted neutrals (cream, charcoal, grey, navy) with one restrained accent color per frame
- Texture: minimal — only materials carry texture (metal, ceramic, rope, fabric); no grain, no canvas, no noise
- Density: selective — high detail at focal points (face, hands, mechanical joints), everything secondary simplified for readability

**EN render block:**
"stylized semi-realistic concept art animation, clean digital painting with large smooth value planes, minimal visible brushstrokes, painted edges without ink outlines, soft diffused lighting with strong fill and low-contrast shadows, muted palette of cream, charcoal, grey and navy with one restrained accent color, believable materials — metal, ceramic, fabric, skin — without photorealism, clean readable silhouettes, simplified secondary forms with high detail reserved for focal points, AAA game concept art quality"

**ZH render block:**
"风格化半写实概念艺术动画，大块平滑色值平面的干净数字绘画，笔触极少，无墨线的绘画式边缘，柔和漫射光配强补光与低对比阴影，奶油色、炭黑、灰与藏青的低饱和配色加一个克制的强调色，可信的材质——金属、陶瓷、织物、皮肤——但非照片写实，干净易读的剪影，次要形体简化而焦点处保留高细节，3A游戏概念艺术品质"

**Whole frame:** characters painted in clean value planes with smooth semi-real faces; backgrounds fully present but simplified — big readable shapes, controlled detail, same muted palette; effects (fire, smoke, energy) rendered as clean graphic shapes with broad value transitions — never noisy sims, never photoreal.
**Midjourney tail:** "AAA concept art, League of Legends splash concept, clean plane painting, ArtStation quality" ; `--stylize 200`.
**Note:** this is the SCENE twin of S15 (Concept Showcase) in x-viral-idea-engine's STYLE-STORY-BANK — same paint, but S15 adds the ivory studio-void background for X showcase posts. This version keeps full environments and is the only one of the two allowed in films. Weakness to know: this style is composed, not emotional — for big-feeling beats (grief, sacrifice, rage) the house style #12 remains the pick.

---

## TEMPLATE — add a new style

When a reference image fits nothing above, fill this and append it:

```
## [N]. [Style Name]
**Feel:** [one-line gut description]
**Fingerprint:**
- Line: [observed]
- Shading: [observed]
- Eyes/face: [observed]
- Color: [observed]
- Texture: [observed]
- Density: [observed]

**EN render block:**
"[verbatim render description for prompts]"

**ZH render block:**
"[native Chinese twin]"

**Whole frame:** characters [...]; backgrounds [...]; effects [...].
**Midjourney tail:** [sref + phrasing + stylize].
```
