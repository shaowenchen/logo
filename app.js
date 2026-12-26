// Logo 资源库：读取 logos.json，支持关键字搜索与格式筛选，点击复制路径
const grid = document.getElementById('grid');
const q = document.getElementById('q');
const fmt = document.getElementById('fmt');
const countEl = document.getElementById('count');
const emptyEl = document.getElementById('empty');
const toast = document.getElementById('toast');

let items = [];

function toastShow(msg) {
  toast.textContent = msg;
  toast.classList.add('show');
  clearTimeout(toastShow._t);
  toastShow._t = setTimeout(() => toast.classList.remove('show'), 1400);
}

function render(list) {
  grid.innerHTML = '';
  const frag = document.createDocumentFragment();
  for (const it of list) {
    const card = document.createElement('div');
    card.className = 'card';
    card.title = `${it.file}\n${(it.size / 1024).toFixed(0)} KB`;
    card.innerHTML = `
      <img src="${it.file}" alt="${it.name}" loading="lazy">
      <div class="name">${it.name}</div>
      <div class="meta">${it.ext.toUpperCase()} · ${(it.size / 1024).toFixed(0)} KB</div>`;
    card.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(it.file);
        toastShow('已复制 ' + it.file);
      } catch {
        toastShow(it.file);
      }
    });
    frag.appendChild(card);
  }
  grid.appendChild(frag);
  emptyEl.hidden = list.length > 0;
  countEl.textContent = ` 共 ${list.length} / ${items.length} 个`;
}

function apply() {
  const kw = q.value.trim().toLowerCase();
  const f = fmt.value;
  render(items.filter((it) => {
    if (f && it.ext !== f) return false;
    if (!kw) return true;
    return it.name.toLowerCase().includes(kw) ||
      it.tags.some((t) => t.toLowerCase().includes(kw)) ||
      it.file.toLowerCase().includes(kw);
  }));
}

fetch('logos.json')
  .then((r) => r.json())
  .then((data) => {
    items = data.items || [];
    apply();
  })
  .catch(() => {
    emptyEl.hidden = false;
    emptyEl.textContent = 'logos.json 加载失败（先跑 python3 scripts/build.py）';
  });

q.addEventListener('input', apply);
fmt.addEventListener('change', apply);
