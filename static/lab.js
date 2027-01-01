'use strict';

// The lab map and terminal run locally in the browser.
function choose(buttons, selected) {
  buttons.forEach(button => button.setAttribute('aria-pressed', String(button === selected)));
}

function labMap(root) {
  const systems = root.querySelectorAll('[data-node]');
  for (const system of systems) {
    system.addEventListener('click', () => {
      choose(systems, system);
      root.querySelectorAll('.lan-branch').forEach(branch => {
        branch.classList.toggle('on-path', branch.contains(system));
      });
      for (const node of root.querySelectorAll('.node-info')) {
        node.hidden = node.id !== system.getAttribute('aria-controls');
      }
    });
  }
}

function portfolioTerminal(root) {
  const form = root.querySelector('form');
  const input = form.querySelector('input');
  const log = root.querySelector('#shell-log');
  const commands = ['help', 'whoami', 'skills', 'projects', 'homelab', 'status', 'gallery', 'contact', 'clear'];
  const history = [];
  let position = 0, draft = '';
  const projects = [...document.querySelectorAll('.project-card')].map(card => ({
    name: card.querySelector('h3 a').firstChild.textContent.trim(),
    url: card.querySelector('h3 a').getAttribute('href'),
    slug: card.querySelector('[data-gallery]').dataset.gallery
  }));

  function run(raw, remember = true) {
    const text = raw.trim();
    const command = text.toLowerCase();
    if (!text) return;
    if (remember && history[history.length - 1] !== text) {
      history.push(text);
      if (history.length > 40) history.shift();
    }
    position = history.length;
    draft = '';
    input.value = '';
    if (command === 'clear') {
      log.replaceChildren();
      return;
    }
    const result = document.createElement('div');
    result.className = 'shell-result';
    const print = (message, tag = 'p') => {
      const node = document.createElement(tag);
      node.textContent = message;
      result.append(node);
      return node;
    };
    const link = (name, url) => {
      print(name, 'a').setAttribute('href', url);
    };
    print('$ ' + text, 'b');
    switch (command) {
      case 'help':
        print('Explore my work with ' + commands.join(', ') + '.');
        print('Use Up and Down for history. Tab completes a unique command.');
        break;
      case 'whoami':
        print('Tomori Moore · DevOps Engineer');
        print('U.S. veteran working with Windows, Linux, automation and cloud infrastructure.');
        break;
      case 'skills':
        print('Windows Server · Active Directory · Rocky Linux · VMware · Hyper-V');
        print('Docker · GitLab CI/CD · Grafana · PowerShell · Bash');
        link('Explore my toolbox', '#toolkit');
        break;
      case 'projects':
        projects.forEach(project => link(project.name, project.url));
        break;
      case 'homelab':
        print('Rocky Linux monitoring, a Windows domain and a local Kubernetes cluster.');
        link('Explore the homelab map', '#homelab');
        break;
      case 'status':
        print(document.querySelector('.snapshot-date').textContent);
        document.querySelectorAll('.snapshot').forEach(card => {
          const values = [...card.querySelectorAll('.readings > span')].map(item => item.textContent.trim());
          print([card.querySelector('strong').textContent, ...values].join(' · '));
        });
        link('View status dashboard', '#status');
        break;
      case 'gallery':
        projects.forEach(project => {
          const button = print(project.name, 'button');
          button.type = 'button';
          button.dataset.gallery = project.slug;
          button.setAttribute('aria-haspopup', 'dialog');
        });
        break;
      case 'contact':
        link('View contact links', '#connect');
        break;
      default:
        print('Unknown command. Type help for the list.');
    }
    log.append(result);
    if (log.childElementCount > 40) log.firstElementChild.remove();
    log.scrollTop = log.scrollHeight;
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    run(input.value || 'help');
    input.focus({ preventScroll: true });
  });
  root.querySelectorAll('[data-cmd]').forEach(button => {
    button.addEventListener('click', () => run(button.dataset.cmd));
  });
  input.addEventListener('keydown', event => {
    if (event.isComposing || event.ctrlKey || event.altKey || event.metaKey) return;
    if (event.key === 'Tab' && !event.shiftKey && input.value) {
      const matches = commands.filter(name => name.startsWith(input.value.toLowerCase()));
      if (matches.length === 1 && input.value !== matches[0]) {
        event.preventDefault();
        input.value = matches[0];
      }
    }
    if ((event.key === 'ArrowUp' || event.key === 'ArrowDown') && history.length) {
      event.preventDefault();
      if (position === history.length) draft = input.value;
      position = Math.max(0, Math.min(history.length, position + (event.key === 'ArrowUp' ? -1 : 1)));
      input.value = position === history.length ? draft : history[position];
      input.setSelectionRange(input.value.length, input.value.length);
    }
  });
  input.disabled = false;
  form.querySelector('button').disabled = false;
  run('whoami', false);
}

function galleryViewer(dialog) {
  const albums = new Map();
  document.querySelectorAll('template[data-frames]').forEach(source => {
    albums.set(source.dataset.frames, source.content.querySelector('[data-album]'));
  });
  document.querySelectorAll('[data-album]').forEach(album => albums.set(album.dataset.album, album));
  const stage = dialog.querySelector('.viewer-stage');
  const pages = dialog.querySelector('#viewer-index');
  let frames = [], current = 0;
  function show(index) {
    current = (index + frames.length) % frames.length;
    const frame = frames[current];
    const copy = frame.querySelector('.gallery-art').cloneNode(true);
    const image = copy.querySelector('img');
    if (image) image.loading = 'eager';
    stage.replaceChildren(copy);
    dialog.querySelector('#viewer-position').textContent = (current + 1) + ' of ' + frames.length;
    dialog.querySelector('#viewer-title').textContent = frame.dataset.title;
    dialog.querySelector('#viewer-caption').textContent = frame.dataset.caption;
    dialog.querySelector('#viewer-kind').textContent = frame.dataset.kind;
    choose([...pages.children], pages.children[current]);
  }
  document.addEventListener('click', event => {
    const trigger = event.target.closest('button[data-gallery], button[data-frame]');
    if (!trigger) return;
    const album = trigger.closest('[data-album]') || albums.get(trigger.dataset.gallery);
    if (!album) return;
    frames = [...album.querySelectorAll('[data-frame]')];
    dialog.querySelector('#viewer-project').textContent = album.dataset.project;
    pages.replaceChildren();
    frames.forEach((frame, index) => {
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = index + 1;
      button.setAttribute('aria-label', 'Show ' + frame.dataset.title);
      button.addEventListener('click', () => show(index));
      pages.append(button);
    });
    show(Number(trigger.dataset.frame || 0));
    dialog.showModal();
  });
  dialog.querySelectorAll('[data-move]').forEach(button => {
    button.addEventListener('click', () => show(current + Number(button.dataset.move)));
  });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowRight' || event.key === 'ArrowLeft') {
      event.preventDefault();
      show(current + (event.key === 'ArrowRight' ? 1 : -1));
    }
  });
  dialog.addEventListener('close', () => stage.replaceChildren());
}

function rockyHeartbeat(panel) {
  // Use the read-only badge. The ping URL stays on Rocky.
  const badge = 'https://healthchecks.io/b/3/879c4e79-80ee-4160-97e5-7def2d1b6418.json';
  const label = panel.querySelector('.heartbeat-state');
  const states = new Map([['up', 'Online'], ['late', 'Late'], ['down', 'Down']]);
  let timer;
  let request;

  async function refresh() {
    clearTimeout(timer);
    request?.abort();
    if (document.hidden) return;

    const current = new AbortController();
    request = current;
    const timeout = setTimeout(() => current.abort(), 7000);
    let state = 'unknown';
    try {
      const response = await fetch(badge, {
        signal: current.signal, credentials: 'omit', referrerPolicy: 'no-referrer', cache: 'no-store'
      });
      if (response.ok) {
        const data = await response.json();
        if (data.total === 1 && states.has(data.status)) state = data.status;
      }
    } catch {
      // If the badge is unreachable, leave the status unknown.
    } finally {
      clearTimeout(timeout);
    }
    if (current !== request || document.hidden) return;
    if (panel.dataset.state !== state) {
      panel.dataset.state = state;
      label.textContent = states.get(state) || 'Unknown';
    }
    timer = setTimeout(refresh, 60000);
  }

  document.addEventListener('visibilitychange', refresh);
  refresh();
}

const heartbeatPanel = document.querySelector('.rocky-heartbeat');
if (heartbeatPanel) rockyHeartbeat(heartbeatPanel);

const mapPanel = document.querySelector('.lab-map');
if (mapPanel) {
  labMap(mapPanel);
  portfolioTerminal(document.getElementById('terminal'));
}
const galleryDialog = document.getElementById('gallery-viewer');
if (galleryDialog) galleryViewer(galleryDialog);
