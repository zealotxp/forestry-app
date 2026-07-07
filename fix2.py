with open(r'D:\Save\WorkBuddy\2026-06-10-10-15-28\forestry-app\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Truncate at the last nav-fab and add the completion
last_idx = 84120
completion = '''        <div class="nav-fab" onclick="goPage('scan')">
          <svg width="26" height="26" viewBox="0 0 24 24" fill="none"><rect x="3" y="3" width="7" height="7" rx="1" stroke="white" stroke-width="2"/><rect x="14" y="3" width="7" height="7" rx="1" stroke="white" stroke-width="2"/><rect x="3" y="14" width="7" height="7" rx="1" stroke="white" stroke-width="2"/><rect x="14" y="14" width="7" height="7" rx="1" stroke="white" stroke-width="2"/></svg>
        </div>
        <div class="nav-item active" onclick="goPage('mine')">
          <div class="nav-icon">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" stroke="#1a5c2a" stroke-width="2" stroke-linecap="round"/><circle cx="12" cy="7" r="4" stroke="#1a5c2a" stroke-width="2"/></svg>
          </div>
          <span class="nav-label">我的</span>
        </div>
      </div>
    </div>

    <!-- PAGE: DETAIL -->
    <div class="page" id="page-detail">
      <div class="page-header">
        <div class="back-btn" onclick="goBack()">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M15 18l-6-6 6-6" stroke="#1a5c2a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </div>
        <div>
          <div class="page-title">采集详情</div>
          <div class="page-subtitle">SC-2026-001234</div>
        </div>
        <div class="page-action" onclick="showToast('更多操作')">···</div>
      </div>

      <div class="detail-scroll">
        <div class="detail-photos" onclick="cyclePhoto()">
          <div class="detail-photo-slider" id="photoSlider">
            <div class="detail-photo dp1">🌲</div>
            <div class="detail-photo dp2">🌿</div>
            <div class="detail-photo dp3">🔬</div>
          </div>
          <div class="photo-indicators">
            <div class="pi-dot active" id="pi0"></div>
            <div class="pi-dot" id="pi1"></div>
            <div class="pi-dot" id="pi2"></div>
          </div>
        </div>

        <div class="detail-body">
          <div class="detail-header">
            <div class="detail-name">马尾松 Pinus massoniana</div>
            <div class="detail-tags">
              <div class="detail-tag">植物种子</div>
              <div class="detail-tag type">松科</div>
              <div class="detail-tag status">已上传</div>
            </div>
            <div class="detail-id">采集编号：SC-2026-001234 · 拉丁名：Pinus massoniana Lamb.</div>
          </div>

          <div class="info-grid">
            <div class="info-item"><div class="info-label">采集日期</div><div class="info-value">2026-06-10</div></div>
            <div class="info-item"><div class="info-label">采集人</div><div class="info-value">张研究员</div></div>
            <div class="info-item"><div class="info-label">采集地点</div><div class="info-value">湖南省长沙市</div></div>
            <div class="info-item"><div class="info-label">海拔高度</div><div class="info-value">286 m</div></div>
            <div class="info-item"><div class="info-label">采集数量</div><div class="info-value">150 g</div></div>
            <div class="info-item"><div class="info-label">成熟度</div><div class="info-value">完全成熟</div></div>
            <div class="info-item"><div class="info-label">母树树龄</div><div class="info-value">35 年</div></div>
            <div class="info-item"><div class="info-label">母树胸径</div><div class="info-value">28.5 cm</div></div>
            <div class="info-item full"><div class="info-label">GPS坐标</div><div class="info-value">N28°23'45" E112°56'32" 海拔:286m</div></div>
            <div class="info-item full"><div class="info-label">生境描述</div><div class="info-value">山坡针叶混交林，植被覆盖度约80%，周边有多株同龄马尾松</div></div>
            <div class="info-item full"><div class="info-label">备注</div><div class="info-value">采集时发现周边有多株同龄马尾松，建议扩大采集范围。</div></div>
          </div>

          <div style="background:white;border-radius:var(--radius-lg);padding:14px;margin-top:10px;box-shadow:var(--shadow-sm)">
            <div style="font-size:13px;font-weight:600;color:var(--text-primary);margin-bottom:12px">审核记录</div>
            <div style="display:flex;flex-direction:column;gap:10px">
              <div style="display:flex;gap:10px;align-items:flex-start">
                <div style="width:28px;height:28px;border-radius:50%;background:#d1e7dd;display:flex;align-items:center;justify-content:center;flex-shrink:0">
                  <svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M9 11l3 3L22 4" stroke="#0f5132" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>
                </div>
                <div><div style="font-size:12px;font-weight:500;color:var(--text-primary)">一级审核通过</div><div style="font-size:11px;color:var(--text-muted)">审核人：李主任 · 2026-06-10 14:32</div></div>
              </div>
              <div style="display:flex;gap:10px;align-items:flex-start">
                <div style="width:28px;height:28px;border-radius:50%;background:#d0e4f5;display:flex;align-items:center;justify-content:center;flex-shrink:0">
                  <svg width="12" height="12" viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="10" stroke="#055160" stroke-width="2"/><line x1="12" y1="8" x2="12" y2="12" stroke="#055160" stroke-width="2" stroke-linecap="round"/><line x1="12" y1="16" x2="12.01" y2="16" stroke="#055160" stroke-width="2" stroke-linecap="round"/></svg>
                </div>
                <div><div style="font-size:12px;font-weight:500;color:var(--text-primary)">数据上传成功</div><div style="font-size:11px;color:var(--text-muted)">系统自动 · 2026-06-10 11:05</div></div>
              </div>
              <div style="display:flex;gap:10px;align-items:flex-start">
                <div style="width:28px;height:28px;border-radius:50%;background:#e8f5ec;display:flex;align-items:center;justify-content:center;flex-shrink:0">
                  <svg width="12" height="12" viewBox="0 0 24 24" fill="none"><path d="M12 2L8 7H4l2 4-2 4h4l4 7 4-7h4l-2-4 2-4h-4L12 2z" stroke="#2d8a47" stroke-width="1.5"/></svg>
                </div>
                <div><div style="font-size:12px;font-weight:500;color:var(--text-primary)">采集记录创建</div><div style="font-size:11px;color:var(--text-muted)">张研究员 · 2026-06-10 09:23</div></div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="detail-footer">
        <button class="btn-edit" onclick="goPage('collect')">编辑记录</button>
        <button class="btn-upload" onclick="showToast('已加入上传队列')">提交上传</button>
      </div>
    </div>

    <div class="toast" id="toast"></div>
    <div class="loading-overlay" id="loadingOverlay">
      <div class="loading-spinner"></div>
      <div class="loading-text" id="loadingText">上传中...</div>
    </div>

  </div>
</div>

<script>
let currentPage = 'login';
let prevPage = null;

function goPage(name) {
  const cur = document.getElementById('page-' + currentPage);
  const next = document.getElementById('page-' + name);
  if (!next || currentPage === name) return;
  prevPage = currentPage;
  cur.classList.remove('active');
  cur.style.display = 'none';
  next.style.display = 'flex';
  next.offsetHeight;
  next.classList.add('active');
  currentPage = name;
}

function goBack() { goPage(prevPage || 'home'); }

let toastTimer = null;
function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.classList.add('show');
  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => t.classList.remove('show'), 2000);
}

function switchTab(el) {
  el.parentElement.querySelectorAll('.type-tab').forEach(t => t.classList.remove('active'));
  el.classList.add('active');
  showToast('切换至：' + el.textContent.trim());
}

function switchUploadTab(el) {
  el.parentElement.querySelectorAll('.upload-tab').forEach(t => t.classList.remove('active'));
  el.classList.add('active');
}

function switchScanMode(el) {
  el.parentElement.querySelectorAll('.scan-pill').forEach(p => { p.classList.remove('active'); p.classList.add('inactive'); });
  el.classList.remove('inactive');
  el.classList.add('active');
}

function toggleCheck(el) {
  el.classList.toggle('checked');
  el.innerHTML = el.classList.contains('checked')
    ? '<svg width="10" height="8" viewBox="0 0 10 8" fill="none"><path d="M1 4l3 3 5-6" stroke="white" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    : '';
}

function showSaveSuccess() {
  const overlay = document.getElementById('loadingOverlay');
  const text = document.getElementById('loadingText');
  text.textContent = '正在保存记录...';
  overlay.classList.add('show');
  setTimeout(() => {
    text.textContent = '保存成功！';
    setTimeout(() => {
      overlay.classList.remove('show');
      showToast('采集记录已保存');
      goPage('upload');
    }, 800);
  }, 1200);
}

function showUploadProgress() {
  const overlay = document.getElementById('loadingOverlay');
  const text = document.getElementById('loadingText');
  text.textContent = '正在上传数据 (1/7)...';
  overlay.classList.add('show');
  let count = 1;
  const interval = setInterval(() => {
    count++;
    if (count <= 7) {
      text.textContent = '正在上传数据 (' + count + '/7)...';
    } else {
      clearInterval(interval);
      text.textContent = '上传完成！';
      document.querySelectorAll('.progress-fill').forEach(f => f.style.width = '100%');
      document.querySelectorAll('.upload-percent').forEach(p => p.textContent = '100%');
      document.querySelectorAll('.upload-action').forEach(a => {
        a.textContent = '已完成';
        a.style.background = '#d1e7dd';
        a.style.color = '#0f5132';
      });
      setTimeout(() => {
        overlay.classList.remove('show');
        showToast('全部数据上传成功');
      }, 800);
    }
  }, 400);
}

function showLogoutConfirm() {
  if (confirm('确定要退出登录吗？')) {
    goPage('login');
    showToast('已退出登录');
  }
}

let currentPhoto = 0;
function cyclePhoto() {
  currentPhoto = (currentPhoto + 1) % 3;
  const slider = document.getElementById('photoSlider');
  if (slider) slider.style.transform = 'translateX(-' + (currentPhoto * 33.33) + '%)';
  for (let i = 0; i < 3; i++) {
    const dot = document.getElementById('pi' + i);
    if (dot) dot.classList.toggle('active', i === currentPhoto);
  }
}

document.querySelectorAll('.toggle').forEach(toggle => {
  toggle.addEventListener('click', () => {
    toggle.classList.toggle('off');
    const isOn = !toggle.classList.contains('off');
    const nameEl = toggle.closest('.setting-item').querySelector('.setting-name');
    if (nameEl) showToast(nameEl.textContent + '：' + (isOn ? '已开启' : '已关闭'));
  });
});
</script>
</body>
</html>'''

new_content = content[:last_idx] + completion

with open(r'D:\Save\WorkBuddy\2026-06-10-10-15-28\forestry-app\index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)

print('Done! Total chars:', len(new_content))
print('Total lines:', new_content.count('\n'))
