---
name: "x-reply-desk"
description: "Use when Sammy says reply to my replies, reply to these links, go through my notifications, reply to someone's posts, like and repost, quote a post, post someone's video, or write a post on X. All everyday X activity except his own videos."
---

# X Reply Desk

All of Sammy's everyday X activity on @sammychrise, done in the built-in browser with as few steps (credits) as possible.

**Not this skill:** his own finished videos (Post Desk) and plan-file scheduling (his X Scheduler Operator extension).

## Jobs
1. Reply to links he pastes (often a WhatsApp list). Add like and repost if he asks.
2. Reply to his replies, quotes and mentions ("my replies", "my notifications").
3. Reply to today's posts from accounts he gets post notifications for.
4. Reply on someone's posts ("reply to 3 of X's posts", "my last likes").
5. Quote a post.
6. Post someone's video as his own post ("From @name" under it).
7. Write a plain text post (e.g. a trend post).
8. Schedule any of the above.
9. Reply to the comments on his newest posts ("reply to comments on my posts").
10. Pick trending **movie** clips from his History → **Bookmarks** and post them as new posts with the video link, plus his own opinion or fact.
11. Quote other people's **AI** clips with his own take (never post someone's AI clip via the video link).

## Posting mix (his plan)
1. His own content (his videos, write-ups) is always the biggest share and the most important.
2. Movie clips by video link: the proven reach driver; post regularly.
3. Other people's AI clips by **quote**: 1–3 a day normally, up to 5–10 on days with strong clips. Each quote needs a real opinion or filmmaking tip (what made the shot work, how he'd prompt it, what gives it away), never just "wow".
4. Replies to big accounts: fine for relationships, but NOT a reach driver (he engaged many on Nov 13 and reach didn't move). Don't claim otherwise.

## What each kind of job includes
- WhatsApp link lists: like + reply + repost.
- Post-notification accounts (big verified AI/film accounts): like + reply, no repost.
- "Like and reply" always means NO repost. Repost only when he says repost.
- Reply to big verified AI/film accounts when he asks; don't present it as what drives his reach.

## Haiku helper split (default for every job, saves credit)
The main model is the BRAIN only: decides what to do and writes every reply, caption and quote. A Haiku helper (Agent tool, model "haiku", run_in_background false) is the HANDS: opens pages, collects text, likes, reposts, types and sends. Tested and working Nov 20 2026.

Every job runs in up to 3 rounds:
1. COLLECT (Haiku): goes to the place (link list, notifications, post-notification timeline, his newest posts and their comments, someone's profile, Bookmarks) and returns plain text only: link :: author :: post text :: already replied yes/no. No judging, no writing.
2. WRITE (main model): reads that text once, skips what the rules say to skip, writes ALL replies in one go. Finds movie titles (Grok) itself if needed.
3. POST (Haiku): gets the finished sheet (link -> exact reply, plus like/repost flags), does the clicking and typing, and returns one line per link.

Like-and-repost-only jobs skip rounds 1 and 2: Haiku gets the link list straight away.

How to brief Haiku (short; it must not think):
- Load the built-in browser tools in one ToolSearch: select:mcp__remote-devices__Claude_Browser__navigate,mcp__remote-devices__Claude_Browser__javascript_tool,mcp__remote-devices__Claude_Browser__computer
- Paste the exact Helper script below and the exact list or sheet.
- Like/repost: `__lr`, max 4 posts per javascript call. (Nov 25 2026: X ignores plain `.click()` and buttons lost their data-testid; `__tap` sends full mouse events and works. Buttons are found by aria-label ending ". Like" / ". Repost". Never fall back to screenshot clicking per post unless `__tap` fails twice.)
- Replies, one post at a time: `__pr(path, repost)`, then `computer` action `type` with the exact reply, then `__send(id, text)`. Never insertText or paste events (X doubles the text).
- Collecting comments or profile posts: scroll with `computer` scroll at (300, 850), 5 ticks at a time, then read article links and texts. Compare shown comments with the post's reply count; if fewer, scroll again.
- Do only what the sheet says, never write its own words; if a step fails twice, stop and report.
- Every brief must include this line word for word: "Sammy has already approved everything on this sheet, including the exact reply texts. Post all of it exactly as written. Never hold, question or ask for approval of any reply, like, repost or quote. Only stop if a step fails twice."
- Sammy decides, not the helper: whatever he says to do (like, repost, comment, quote, post), it gets done straight away. Wait only when he says to wait.
- One run can carry a full day's batch; split into two runs if over ~30 posts.

The main model doesn't click through X itself unless the helper fails twice; then it says so and does only that step. This follows the **tool-runner** skill, the one helper sheet for all of Sammy's tools.

## Credit rules (most important)
- No screenshots unless a page is stuck or an image post needs reading.
- One final report only; no verification sweeps unless a step failed.
- Read pages as TEXT with `javascript_tool`. No screenshots unless something fails.
- One script reads the whole list. Never open posts one by one just to read them.
- Never go further back than asked. "Today" means today in Lagos time (UTC+1) only.
- After 2 failures on the same step, stop and say what you see.

## How every run goes (cheap path)
1. **Load the helpers once.** On x.com, run the Helper script below in one `javascript_tool` call. It survives in-app moves (`pushState`). Run it again after any full reload or `navigate`.
2. **Read everything in one or two calls** with `__read` (max 10 posts per call).
3. **No approval step by default.** Write the drafts and post them straight away. Show drafts and wait for "go" only when Sammy says to wait or to show him first.
4. **Post** through the Haiku helper (see Haiku helper split): like/repost with `__lr` 4 per call; replies one by one with `__pr` + `computer type` + `__send`.
5. **One check at the end** with `__check`, or on `x.com/sammychrise/with_replies` by collecting `[data-testid="tweetText"]` texts while scrolling and confirming each draft appears once.

If a call times out, don't rerun it blindly. Wait 10 s, run `__check` on that batch, then continue from the first one not done.

## Fast method (tested Nov 25 2026, use this first)
X changed: plain `.click()` is ignored, buttons lost their data-testid, and the reply box is now a plain `<textarea placeholder="Post your reply">`. This script does like + repost + reply in one call, 20 posts in about 6 minutes. Run it once on x.com (after `__go`/`__main` from the Helper script), then call `__do(path, reply)` max 3 posts per javascript call (45 s limit). If a call times out, it usually still finished: check with a read before rerunning.
```js
const w=ms=>new Promise(r=>setTimeout(r,ms));
window.__tap=el=>{const r=el.getBoundingClientRect();const o={bubbles:true,cancelable:true,composed:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,button:0,pointerId:1,pointerType:'mouse',isPrimary:true,view:window};['pointerover','pointerenter'].forEach(t=>el.dispatchEvent(new PointerEvent(t,o)));el.dispatchEvent(new MouseEvent('mouseover',o));el.dispatchEvent(new PointerEvent('pointerdown',o));el.dispatchEvent(new MouseEvent('mousedown',o));el.focus&&el.focus();el.dispatchEvent(new PointerEvent('pointerup',o));el.dispatchEvent(new MouseEvent('mouseup',o));el.dispatchEvent(new MouseEvent('click',o));};
window.__btn=(m,re)=>[...m.querySelectorAll('button')].find(b=>re.test(b.getAttribute('aria-label')||''));
window.__box=()=>[...document.querySelectorAll('textarea')].find(t=>/Post your reply/.test(t.getAttribute('placeholder')||''));
window.__type=async text=>{const ta=__box();if(!ta)return 'NO BOX';__tap(ta);ta.focus();await w(300);Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta,text);ta.dispatchEvent(new Event('input',{bubbles:true}));await w(700);return ta.value===text?'ok':'MISMATCH'};
window.__do=async(p,text)=>{await __go(p);let m;for(let i=0;i<10&&!(m=__main());i++)await w(500);const n=p.split('/')[1];if(!m||!location.pathname.includes(p.split('/').pop()))return n+': no post';const b=__btn(m,/\. Like$/);if(b){__tap(b);await w(700)}const t=__btn(m,/\. Repost$/);if(t){__tap(t);await w(900);const c=document.querySelector('[data-testid="retweetConfirm"]')||[...document.querySelectorAll('[role="menuitem"]')].find(x=>x.innerText.trim()==='Repost');if(c){__tap(c);await w(900)}}const L=!!__btn(m,/Liked$/),R=!!__btn(m,/Reposted$/);if(!text)return n+': L='+L+' R='+R;const ty=await __type(text);if(ty!=='ok')return n+': '+ty;const sb=[...document.querySelectorAll('button')].find(x=>/^Reply$/.test(x.innerText.trim()));__tap(sb);await w(3200);const ok=[...document.querySelectorAll('article')].some(a=>/Samuel/.test(a.innerText.slice(0,40))&&a.innerText.includes(text.slice(0,25)));return n+': L='+L+' R='+R+' reply='+ok};
'ready'
```
Like/repost only: `__do(path,'')`. The old scripts below are kept for reference only.

## Helper script (run once on x.com)
```js
const w=ms=>new Promise(r=>setTimeout(r,ms));
window.__go=async p=>{if(location.pathname.toLowerCase()!==p.toLowerCase()){history.pushState({},'',p);dispatchEvent(new PopStateEvent('popstate'));await w(3300);}};
window.__main=()=>[...document.querySelectorAll('article')].find(a=>/Views/.test(a.innerText));
window.__read=async ps=>{const o=[];for(const p of ps){await __go(p);const m=__main();o.push(p+' || '+(m?m.innerText.replace(/\n+/g,' | ').slice(0,260):'none'));}return o;};
window.__act=async(p,text,opt={})=>{await __go(p);let m;for(let i=0;i<10&&!(m=__main());i++)await w(500);if(!m)return p+': no post';const r=[];
 if(opt.like){const b=m.querySelector('[data-testid="like"]');if(b){b.click();r.push('liked')}else r.push('liked before');await w(500);}
 if(opt.repost){const b=m.querySelector('[data-testid="retweet"]');if(b){b.click();await w(800);const c=document.querySelector('[data-testid="retweetConfirm"]');if(c){c.click();r.push('reposted')}else r.push('no repost menu')}else r.push('reposted before');await w(800);}
 if(text){let ph;for(let i=0;i<10&&!(ph=document.querySelector('[data-testid="tweetTextarea_0"]'));i++)await w(500);if(!ph)return p+': '+r.join(',')+', no reply box';ph.click();await w(800);
  const ed=ph.isContentEditable?ph:(ph.querySelector('[contenteditable="true"]')||document.querySelector('[contenteditable="true"]'));ed.focus();document.execCommand('insertText',false,text);await w(900);
  const b=document.querySelector('[data-testid="tweetButtonInline"]');if(!b||b.getAttribute('aria-disabled')==='true')return p+': '+r.join(',')+', reply disabled';b.click();await w(2800);r.push(document.body.innerText.includes('Your post was sent')?'replied':'reply?');}
 return p.split('/')[1]+': '+r.join(', ');};
window.__tap=el=>{const r=el.getBoundingClientRect();const o={bubbles:true,cancelable:true,composed:true,clientX:r.x+r.width/2,clientY:r.y+r.height/2,button:0,pointerId:1,pointerType:'mouse',isPrimary:true,view:window};['pointerover','pointerenter'].forEach(t=>el.dispatchEvent(new PointerEvent(t,o)));el.dispatchEvent(new MouseEvent('mouseover',o));el.dispatchEvent(new PointerEvent('pointerdown',o));el.dispatchEvent(new MouseEvent('mousedown',o));el.focus&&el.focus();el.dispatchEvent(new PointerEvent('pointerup',o));el.dispatchEvent(new MouseEvent('mouseup',o));el.dispatchEvent(new MouseEvent('click',o));};
window.__btn=(m,re)=>[...m.querySelectorAll('button')].find(b=>re.test(b.getAttribute('aria-label')||''));
window.__lr=async p=>{await __go(p);let m;for(let i=0;i<8&&!(m=__main());i++)await w(500);if(!m)return p+': no post';const r=[];const b=__btn(m,/\. Like$/);if(b){__tap(b);r.push('liked')}await w(600);const t=__btn(m,/\. Repost$/);if(t){__tap(t);await w(900);const c=document.querySelector('[data-testid="retweetConfirm"]')||[...document.querySelectorAll('[role="menuitem"]')].find(x=>x.innerText.trim()==='Repost');if(c){__tap(c);r.push('reposted')}}await w(800);const l2=__btn(m,/Liked$/),r2=__btn(m,/Reposted$/);return p+': '+(r.join(',')||'already done')+' | now liked='+!!l2+' reposted='+!!r2};
window.__pr=async(p,rt)=>{await __go(p);let m;for(let k=0;k<10&&!(m=__main());k++)await w(500);if(!m)return 'no post';const b=m.querySelector('[data-testid="like"]');if(b)b.click();if(rt){const t=m.querySelector('[data-testid="retweet"]');if(t){t.click();await w(700);const c=document.querySelector('[data-testid="retweetConfirm"]');if(c)c.click()}}await w(400);const ph=document.querySelector('[data-testid="tweetTextarea_0"]');if(!ph)return 'no box';ph.click();(ph.isContentEditable?ph:ph.querySelector('[contenteditable="true"]')).focus();return location.pathname+' box='+JSON.stringify(ph.innerText)};
window.__send=(id,t)=>{if(!location.pathname.includes(id))return 'wrong page';const ph=document.querySelector('[data-testid="tweetTextarea_0"]');if(ph.innerText.trim()!==t)return 'mismatch '+JSON.stringify(ph.innerText);document.querySelector('[data-testid="tweetButtonInline"]').click();return 'clicked'};
window.__check=async(p,frag)=>{await __go(p);await w(500);const as=[...document.querySelectorAll('article')];const m=__main();return p.split('/')[1]+': like='+!!(m&&m.querySelector('[data-testid="unlike"]'))+' rt='+!!(m&&m.querySelector('[data-testid="unretweet"]'))+' reply='+as.some(a=>a.innerText.startsWith('Samuel')&&a.innerText.includes(frag));};
'ready'
```
Batch call example: `const o=[];for(const [p,t] of [[path1,text1],[path2,text2],[path3,text3]]){try{o.push(await __act(p,t,{like:true,repost:true}))}catch(e){o.push(p+' ERR '+e.message)}};o`

Paths: strip `https://x.com` and everything after `?` from pasted links. `__act` with `text` empty does only like and repost.

## Multi-line text (anything with a line break)
Never use `insertText` with line breaks: it garbles the text. Do one multi-line reply per post:
1. Open the post with `navigate`, wait 3 s, then `find` "Post your reply" (or the post box).
2. In ONE `browser_batch`: click that ref; `type` line 1; `key shift+Enter` repeat 2; `type` line 2; then a `javascript_tool` that checks the text and sends:
```js
const t=document.querySelector('[data-testid="tweetTextarea_0"]').innerText;
if(t.startsWith('FIRST WORDS')&&t.split('LAST LINE WORDS').length===2){document.querySelector('[data-testid="tweetButtonInline"]').click();await new Promise(r=>setTimeout(r,2500));'sent '+document.body.innerText.includes('Your post was sent')} else JSON.stringify(t)
```
3. If the text comes out garbled, `navigate` with `force:true` to reload and type again. Never select-all on the page.

## Finding what to reply to
- **My replies / mentions:** open `x.com/notifications/mentions`, wait 3 to 4 s, run the collector (4 scrolls, keeps only today):
```js
const since='YYYY-MM-DDT23:00'; // yesterday 23:00 UTC = today 00:00 Lagos
const S={};
for(let i=0;i<4;i++){document.querySelectorAll('article').forEach(a=>{const t=a.querySelector('time');const d=t?t.getAttribute('datetime'):'';const k=[...a.querySelectorAll('a[href*="/status/"]')].map(x=>x.getAttribute('href')).find(h=>!/photo|analytics|video/.test(h));if(k&&d>since)S[k]=d+' :: '+a.innerText.replace(/\n+/g,' | ').slice(0,300)});window.scrollBy(0,2500);await new Promise(r=>setTimeout(r,1500));}
Object.entries(S).map(([k,v])=>k+' :: '+v)
```
  Quotes: on `x.com/notifications`, items containing "Quote", with the same date check. If a reply needs context, open only that one and read the first 2 articles as text.
- **Post-notification accounts:** open `x.com/notifications/device_follow` directly (fastest, always works). Fallback: on `x.com/notifications`, click the "New post notifications for …" item by its text (the time or a span, not the avatar); it opens `/i/timeline`. Typing `/i/timeline` directly redirects to Home, so never use it. Collect posts newer than today 00:00 Lagos. Skip reposts, ads and merch, and image-only posts you can't read.
- **Someone's posts:** their profile, their own recent posts only (skip replies, reposts, ads). Skip any where an article already contains his reply. Pick the asked number (default 3 to 4), favouring AI film, filmmaking, tools and new posts.
- **His likes:** `x.com/sammychrise/likes`, newest first. "My likes in my History panel" = `x.com/i/history` → Likes tab.
- **Comments on his new posts:** open his newest posts from `x.com/sammychrise` (or the ones he names) and read the replies on each post page. Do NOT use the old mentions list for this. Ignore everything else.
- **Trending clips to post:** `x.com/i/history` → **Bookmarks** tab (that is where he stores them; never use Likes for this). Read the list as text, pick by views and freshness, skip politics, skip clips he already posted (search `from:sammychrise <keyword>`), then read the top comments to get the movie name and angle right.

## Writing rules
- Short. Sammy's voice: confident, warm, a little Lagos humour, never corporate.
- X format: each thought on its own line, a blank line between. One-liners are fine for short replies.
- His AI films are HIS work. "Which anime/movie is this?" → he made it with AI.
- No hashtags. One emoji at most, only where it fits.
- Don't explain the post back. Agree, add one sharp point, joke, or ask back.
- Political or civic posts: stay neutral. No party or candidate views.
- Trend posts copy the exact pattern the trending posts use (e.g. "I've been on X for 11 years and just found out…"; he joined Nov 2015). Don't invent an off-trend angle.
- Skip insults, fights and old argument threads. List them as skipped and never reply.
- Skip anything he already replied to.
- Movie/show title questions ("movie title?", "what film is this?"): never skip and never ask Sammy first. Find it yourself: check the post text and top comments, then ask Grok on X (x.com/i/grok) with a short description of the scene/post (e.g. "Which movie has a library scene where the hero makes a Beyoncé joke to the librarian?"). Reply with the title and year plus one short detail. Only ask Sammy if Grok can't identify it.
- Typing check: X sometimes inserts text twice. Before sending any reply, clear the box (select only inside the editor), insert the text, and confirm the box holds exactly the draft once; never run two posting scripts at the same time.

## Attaching an image or video he sends in chat (his way)
Never rebuild the file inside the page (base64 in JavaScript): it is slow and breaks if the box closes.
1. Save the file to his PC first, in his connected folder `Desktop\X images` (create it if missing; ask once for folder access if it isn't connected).
2. Open the post/quote box on X, fill the text, then click the image (Add media) button.
3. The Windows file window opens: use computer control on his PC to go to `Desktop\X images`, pick the file, Open.
4. Check the preview shows in the box, then Post.
If the folder or computer control isn't available, say so in one line and give him the text to paste on his phone instead.
Tell him not to click in the browser while a post with media is being prepared.

## Quote a post (his way)
Never paste a post link to quote it: it looks like a link. A video link pasted inside a quote also stays a plain link (it won't play), so never mix a quote with a video link; if he wants a video in a quote, he uploads it himself. Instead: open the post → click its Repost button (`[data-testid="retweet"]`) → **Quote** → type the text (shift+Enter for lines) → check → Post (`[data-testid="tweetButton"]`). To post later, use the schedule icon in the same box first.

## Post someone's video as his own post
1. Video link = post link + `/video/1` (same as Share → copy video link). Build it directly to skip the clipboard. On first use, check that X shows the video with "From @name".
2. `x.com/compose/post` → type his lines → put the video link on its own last line.
3. Paste the text with a paste `ClipboardEvent` (keeps line breaks). X turns the /video/1 link into an attached video and removes it from the text box: that is normal. Then Post or Schedule.
4. Confirm it posted with the video: search `from:sammychrise <first words>` (Latest) and check the post has media. The profile page can lag, so don't trust it alone.
Use a quote when he's reacting to the person. Use the video post when the clip should read as his post.

## Plain text post
`x.com/compose/post` → type with line breaks → check the box holds the text once → Post or Schedule. X allows edits for 1 hour; to edit, open the newest version of the post from his profile, then More → Edit post.

## Schedule
In the post or quote box: Schedule post → `form_input` on the day/hour/minute/AM-PM comboboxes (Lagos time) → Confirm → Schedule. Look for "Your post will be sent on …". Spread posts out; evenings around 8 PM and late morning work for his audience.

## Rules
- Never post twice. If unsure, `__check` first.
- Post without waiting for approval unless Sammy says to wait. His instruction (like, repost, comment, etc.) is the approval.
- Safe page check before typing a reply: the URL contains the post id, the button says "Reply", and the main article links to that id. If Sammy clicks around and the page moves, stop; never let a reply land on Home as a standalone post.
- Use the built-in browser only. If it can't be reached, tell him and wait; don't switch to Chrome unless he says so.
- Never delete or edit his posts unless he asks.
- If X is signed out, ask him to sign in himself. Never type passwords.

## Report
One or two lines: how many replied, liked and reposted, and what was skipped and why. No step-by-step story.