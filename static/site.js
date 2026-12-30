const filters = [...document.querySelectorAll('[data-filter]')];
const projects = [...document.querySelectorAll('[data-category]')];
const count = document.getElementById('project-count');
for(const button of filters) button.addEventListener('click', () => {
  const filter=button.dataset.filter;
  let n=0;
  for(const project of projects){const show=filter==='all'||project.dataset.category===filter;project.hidden=!show;if(show)n++;}
  filters.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
  count.textContent=n+(n===1?' project':' projects');
});
const layers={
 monitor:['Rocky Linux / Docker','Prometheus · Grafana · Uptime Kuma','A foundation for service visibility.','operations-stack'],
 infra:['Hyper-V / Enterprise Lab','Windows Server · Active Directory · DNS','Identity and domain-joined endpoints.','enterprise-lab'],
 deploy:['GitLab / Container Delivery','Build · Registry · Kubernetes','A repeatable delivery learning environment.','container-delivery']
};
const layerButtons=[...document.querySelectorAll('[data-layer]')];
for(const button of layerButtons) button.addEventListener('click',()=>{
 const data=layers[button.dataset.layer];
 ['layer-title','layer-line','layer-note'].forEach((id,i)=>document.getElementById(id).textContent=data[i]);
 layerButtons.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
 const link=document.querySelector('.status-bottom .case-link');
 link.href=document.querySelector('.preview-details')?'#project-'+data[3]:'/projects/'+data[3]+'/';
});

// Keep one complete, accessible job title. Only its visible letters animate.
function typeHeadline(title) {
  const lines = [...title.querySelectorAll('.typed-line')];
  const [first, second] = lines.map(line => line.textContent);
  const fullLength = first.length + second.length;
  const motion = window.matchMedia('(prefers-reduced-motion: no-preference)');
  const holdMs = 3850;
  let length, deleting, timer;

  function render() {
    lines[0].textContent = first.slice(0, length);
    lines[1].textContent = second.slice(0, Math.max(0, length - first.length));
    lines[0].classList.toggle('cursor', length <= first.length);
    lines[1].classList.toggle('cursor', length > first.length);
  }

  function step() {
    length += deleting ? -1 : 1;
    if (length === 0) deleting = false;
    if (length === fullLength) deleting = true;
    render();
    timer = window.setTimeout(step, length === fullLength ? holdMs : deleting ? 28 : 78);
  }

  function sync() {
    window.clearTimeout(timer);
    title.classList.toggle('typing', motion.matches);
    deleting = false;
    if (motion.matches) {
      length = 0;
      step();
    } else {
      length = fullLength;
      render();
    }
  }

  motion.addEventListener('change', sync);
  sync();
}

const roleTitle = document.querySelector('.role-title');
if (roleTitle) typeHeadline(roleTitle);
