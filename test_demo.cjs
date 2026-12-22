// Dependency-free smoke test of the single-file demo. No network or model.
const fs = require("node:fs"), vm = require("node:vm"), assert = require("node:assert/strict");
const html = fs.readFileSync(__dirname+"/demo.html","utf8");
const ids = {}, events = {};
class Element {
  constructor(tag) {
    this.tag=tag; this.children=[]; this.attrs={}; this.value=""; this.hidden=false;
  }
  setAttribute(k,v){ this.attrs[k]=String(v) }
  removeAttribute(k){ delete this.attrs[k] }
  addEventListener(k,v){ this["on"+k]=v }
  append(...nodes){ this.children.push(...nodes) }
  add(n){ this.append(n) }
  replaceChildren(...nodes){ this.children=nodes }
  get hash(){ return this.href }
  focus(){}
  scrollIntoView(){}
}
for (const m of html.matchAll(/<([a-z0-9]+)[^>]*?\sid="([^"]+)"[^>]*>/g)){
  assert(!ids[m[2]],"duplicate "+m[2]);
  const n = ids[m[2]]=new Element(m[1]);
  n.id=m[2]; n.hidden=m[0].includes(" hidden");
}
const nav = ["directory","compare","draft","about"].map(id=>Object.assign(new Element("a"),{href:"#"+id,textContent:id}));
const document = {
  getElementById:id=>ids[id],createElement:tag=>new Element(tag),createElementNS:(ns,tag)=>new Element(tag),
  querySelectorAll:q=>{
    if(q==="nav a")return nav;
    if(q==="main>section")return Object.values(ids).filter(e=>e.tag==="section");
    if(q==="#editor input,#editor textarea")return [ids.alias,ids.question,ids.qtag,ids.help,ids.otag];
    throw Error(q);
  }
};
const ctx={document,window:{addEventListener:(k,f)=>events[k]=f,scrollTo(){}},location:{hash:""},Option:Element,Blob,URL};
vm.runInNewContext(html.split("<script>")[1].split("</script>")[0],ctx);
const go=hash=>{ctx.location.hash=hash;events.hashchange()};
assert.equal(ids.cards.children.length,9);
for(const [id,v,count] of [["area","Algorithms",2],["kind","ask",1],["search","zz",0]]){
  ids[id].value=v;ids[id].oninput();assert.equal(ids.cards.children.length,count);
}
ids.reset.onclick();assert.equal(ids.cards.children.length,9);
go("#compare");
const links=ids.scenarios.children.map(x=>x.href);
assert.equal(new Set(links).size,8);
for(const c of ids.cards.children)assert(links.includes(c.children.at(-1).children.at(-1).href));
const expected=["Worth exploring","Worth exploring","Unlikely fit","Unlikely fit","Skipped","Worth exploring","Unlikely fit","Unclear"];
links.forEach((link,i)=>{
  go(link);
  if(i!==4){
    assert(ids.pair.hidden);
    ids.baseline.children[0].onclick();
    assert(!ids.decision.hidden);
    ids.vote.children[2].onclick();
    assert(ids.thanks.textContent.includes("I’d pass"));
  }else{
    assert(ids.decision.hidden && ids.baseline.hidden);
    assert(!JSON.stringify(ids.pair).includes("voter tables"));
  }
  const [,tag,semantic]=ids.verdicts.children;
  assert.equal(semantic.children[1].textContent,expected[i]);
  assert.equal(tag.children[1].textContent,i===4?"Skipped":[1,3,6].includes(i)?"Possible introduction":"No suggestion");
  ids.again.onclick();
  assert.equal(ids.pair.hidden,i!==4);
});
go("#about");assert(!ids.about.hidden && ids.directory.hidden);
go("#draft");ids.alias.value="Example";ids.help.value="<b>test</b>";
ids.otag.value="Invalid";ids.create.onclick();assert(ids.draftOut.hidden);
ids.otag.value="good-tag";ids.create.onclick();
const draft=JSON.parse(ids.json.textContent);
assert.equal(draft.listing,"off");assert.equal(draft.offers[0].text,ids.help.value);
ids.erase.onclick();assert(ids.draftOut.hidden && !ids.help.value);
assert(!/<script[^>]+src=|<iframe|\bfetch\(|localStorage|sessionStorage/i.test(html));
console.log("Directory, filters, eight comparisons, withdrawal, navigation and draft passed.");
