'use strict';

// Keep these interactions local to this page. No server or shell is contacted.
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

// These examples illustrate the chart layout and do not represent lab uptime.
const sampleTimes = {
  'Prometheus': {
    1: [28,30,26,27,33,31,39,36,29,31,29,30,33,32,39,45,36,34,30,31,28,29,33,30,32],
    24: [34,32,37,39,35,47,36,31,29,28,31,32,34,42,35,32,29,27,26,28,34,31,33,28,32]
  },
  'Grafana': {
    1: [65,60,62,74,82,74,65,64,66,68,69,63,62,66,63,65,70,75,73,83,70,72,69,67,66],
    24: [60,67,63,65,67,61,65,73,75,81,76,70,61,59,62,65,74,78,90,73,72,75,67,65,66]
  },
  'cAdvisor': {
    1: [18,16,16,14,15,18,19,18,17,24,18,20,15,16,16,19,21,20,18,16,14,16,18,16,19],
    24: [16,15,16,15,16,23,20,18,17,19,16,14,15,19,20,25,21,20,18,17,16,19,18,18,19]
  },
  'Uptime Kuma': {
    1: [37,36,42,44,43,38,35,40,37,40,43,42,37,34,31,37,35,42,44,39,36,35,37,38,41],
    24: [45,43,41,42,47,50,47,40,36,37,34,43,41,39,42,45,43,38,39,37,34,37,38,37,41]
  }
};

function statusDashboard(root) {
  const services = root.querySelectorAll('[data-service]');
  const ranges = root.querySelectorAll('[data-hours]');
  let selected = services[0], range = ranges[0];
  function draw() {
    const name = selected.dataset.service, hours = range.dataset.hours;
    const values = sampleTimes[name][hours];
    const min = Math.min(...values), max = Math.max(...values);
    const points = values.map((value, i) => [
      3 + 472 * i / (values.length - 1),
      84 - 74 * (value - min) / Math.max(1, max - min)
    ]);
    const line = 'M' + points.map(([x, y]) => x.toFixed(1) + ' ' + y.toFixed(1)).join(' L');
    root.querySelector('#trend-line').setAttribute('d', line);
    root.querySelector('#trend-fill').setAttribute('d', line + ' L475 92H3Z');
    root.querySelector('#trend-dot').setAttribute('cy', points[points.length - 1][1]);
    const period = hours === '1' ? 'Past hour' : 'Past 24 hours';
    root.querySelector('#trend-title').textContent = name + ' sample response times in ms. ' + period + '. ' + values.join(', ');
    root.querySelector('#metric-name').textContent = name + ' response time';
    root.querySelector('#metric-service').textContent = name + ' sample, ' + period + ', ';
    root.querySelector('#metric-value').textContent = values[values.length - 1];
    root.querySelector('#trend-period').textContent = period;
    root.querySelector('#trend-stats').textContent = 'Low ' + min + ' ms · High ' + max + ' ms';
  }
  services.forEach(button => button.addEventListener('click', () => {
    selected = button;
    choose(services, button);
    draw();
  }));
  ranges.forEach(button => button.addEventListener('click', () => {
    range = button;
    choose(ranges, button);
    draw();
  }));
  draw();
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
        print('Sample data · Latest response times');
        Object.entries(sampleTimes).forEach(([name, series]) => {
          print(name + ' · Up · ' + series[1][series[1].length - 1] + ' ms');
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

const mapPanel = document.querySelector('.lab-map');
if (mapPanel) {
  labMap(mapPanel);
  statusDashboard(document.getElementById('status'));
  portfolioTerminal(document.getElementById('terminal'));
}
const galleryDialog = document.getElementById('gallery-viewer');
if (galleryDialog) galleryViewer(galleryDialog);
