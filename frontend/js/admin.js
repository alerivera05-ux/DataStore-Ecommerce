/**
 * Panel de Administración — Lógica
 * Gestión de productos (AVL), pedidos (Cola), usuarios (Hash)
 * Visualización gráfica del Árbol AVL en Canvas
 */

let editingProductId = null;

document.addEventListener('DOMContentLoaded', () => {
  if (!isLoggedIn() || !isAdmin()) {
    showToast('Acceso denegado. Solo administradores.', 'error');
    setTimeout(() => window.location.href = '/', 1000);
    return;
  }
  loadAdminStats();
  loadProductsTable();
  loadOrders();
  loadUsers();
  updateNavbar();
  updateCartCount();
});

function updateNavbar() {
  const user = getUser();
  const actions = document.getElementById('nav-actions');
  const adminLink = document.getElementById('nav-admin-link');

  if (user) {
    actions.innerHTML = `
      <div style="display: flex; align-items: center; gap: 12px;">
        <a href="/profile.html" class="navbar__link" style="font-size: 0.85rem; display: flex; align-items: center; gap: 4px;">
          <span>Mi Perfil</span>
        </a>
        <button class="btn btn-secondary btn-sm" onclick="logout()">Salir</button>
      </div>
    `;
    // Ocultar link de carrito para admin
    const cartLink = document.getElementById('nav-cart-link');
    if (user.rol === 'admin' && cartLink) {
      cartLink.style.display = 'none';
    }

    if (user.rol === 'admin' && adminLink) {
      adminLink.style.display = 'block';
    }
  }
}

function updateCartCount() {
  const countEl = document.getElementById('cart-count');
  const cart = JSON.parse(localStorage.getItem('cart') || '[]');
  const total = cart.reduce((sum, item) => sum + item.cantidad, 0);
  if (countEl) {
    countEl.textContent = total;
    countEl.style.display = total > 0 ? 'inline' : 'none';
  }
}

// ── Tabs ──
function switchAdminTab(tab) {
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
  event.target.classList.add('active');
  document.getElementById(`tab-${tab}`).classList.add('active');
  if (tab === 'tree') loadTreeViz();
}

// ── Stats ──
async function loadAdminStats() {
  const container = document.getElementById('admin-stats');
  try {
    const [treeInfo, hashInfo, queueInfo] = await Promise.all([
      api.products.getTreeInfo(),
      api.auth.getHashInfo(),
      api.orders.getQueueInfo()
    ]);
    container.innerHTML = `
      <div class="stat-card"><div class="stat-card__value">${treeInfo.total_nodos}</div><div class="stat-card__label">Productos (AVL)</div></div>
      <div class="stat-card"><div class="stat-card__value">${treeInfo.altura}</div><div class="stat-card__label">Altura del Árbol</div></div>
      <div class="stat-card"><div class="stat-card__value">${hashInfo.elementos}</div><div class="stat-card__label">Usuarios (Hash)</div></div>
      <div class="stat-card"><div class="stat-card__value">${queueInfo.total_pendientes}</div><div class="stat-card__label">Pedidos Pendientes</div></div>
      <div class="stat-card"><div class="stat-card__value">${treeInfo.balance_raiz}</div><div class="stat-card__label">Balance Raíz</div></div>
      <div class="stat-card"><div class="stat-card__value">${(hashInfo.load_factor * 100).toFixed(1)}%</div><div class="stat-card__label">Load Factor Hash</div></div>
    `;
  } catch (e) { container.innerHTML = '<p style="color:var(--accent-red)">Error al cargar stats</p>'; }
}

// ── Products Table ──
async function loadProductsTable() {
  const tbody = document.getElementById('products-table');
  try {
    const data = await api.products.getAll();
    const products = (data.products || []).sort((a, b) => a.id - b.id);
    tbody.innerHTML = products.map(p => `
      <tr>
        <td>${p.id}</td>
        <td><strong>${p.nombre}</strong></td>
        <td>${formatPrice(p.precio)}</td>
        <td><span class="badge ${p.stock > 10 ? 'badge-green' : p.stock > 0 ? 'badge-orange' : 'badge-red'}">${p.stock}</span></td>
        <td><span class="badge badge-cyan">${p.categoria}</span></td>
        <td>
          <div style="display: flex; gap: 4px;">
            <button class="btn btn-secondary btn-sm" style="font-size: 0.75rem; padding: 4px 8px;" onclick="editProduct(${p.id})">Editar</button>
            <button class="btn btn-danger btn-sm" style="font-size: 0.75rem; padding: 4px 8px;" onclick="deleteProduct(${p.id}, '${p.nombre.replace(/'/g,"\\'")}')">Eliminar</button>
          </div>
        </td>
      </tr>
    `).join('');
  } catch (e) { tbody.innerHTML = '<tr><td colspan="6">Error al cargar</td></tr>'; }
}

async function openProductModal() {
  editingProductId = null;
  document.getElementById('modal-title').textContent = 'Agregar Producto';
  document.getElementById('product-form').reset();
  document.getElementById('p-id-container').style.display = 'none';
  document.getElementById('product-modal').classList.add('active');
}

function closeProductModal() {
  document.getElementById('product-modal').classList.remove('active');
}

async function editProduct(id) {
  try {
    const product = await api.products.getById(id);
    editingProductId = id;
    document.getElementById('modal-title').textContent = 'Editar Producto';
    document.getElementById('p-id-container').style.display = 'block';
    document.getElementById('p-id').value = id;
    document.getElementById('p-nombre').value = product.nombre;
    document.getElementById('p-desc').value = product.descripcion || '';
    document.getElementById('p-precio').value = product.precio;
    document.getElementById('p-stock').value = product.stock;
    document.getElementById('p-cat').value = product.categoria || 'General';
    document.getElementById('product-modal').classList.add('active');
  } catch (e) { showToast('Error al cargar producto', 'error'); }
}

async function saveProduct(e) {
  e.preventDefault();
  const data = {
    nombre: document.getElementById('p-nombre').value,
    descripcion: document.getElementById('p-desc').value,
    precio: parseFloat(document.getElementById('p-precio').value),
    stock: parseInt(document.getElementById('p-stock').value),
    categoria: document.getElementById('p-cat').value,
  };
  try {
    if (editingProductId) {
      await api.products.update(editingProductId, data);
      showToast('Producto actualizado (AVL rebalanceado)', 'success');
    } else {
      await api.products.create(data);
      showToast('Producto insertado en el Árbol AVL', 'success');
    }
    closeProductModal();
    loadProductsTable();
    loadAdminStats();
  } catch (e) { showToast(e.message, 'error'); }
}

async function deleteProduct(id, nombre) {
  if (!confirm(`¿Eliminar "${nombre}" del Árbol AVL?`)) return;
  try {
    await api.products.delete(id);
    showToast(`"${nombre}" eliminado del Árbol AVL`, 'success');
    loadProductsTable();
    loadAdminStats();
  } catch (e) { showToast(e.message, 'error'); }
}

// ── Tree Visualization (Canvas) ──
async function loadTreeViz() {
  try {
    const data = await api.products.getTreeStructure();
    drawTree(data.tree);
  } catch (e) { console.error('Error tree viz:', e); }
}

function drawTree(tree) {
  const canvas = document.getElementById('tree-canvas');
  const ctx = canvas.getContext('2d');

  if (!tree) {
    canvas.width = 400;
    canvas.height = 200;
    ctx.fillStyle = '#6b6f8d';
    ctx.font = '16px Inter, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('Árbol vacío', 200, 100);
    return;
  }

  // Calcular dimensiones
  const nodeRadius = 28;
  const levelHeight = 80;
  const depth = getTreeDepth(tree);
  const width = Math.max(800, Math.pow(2, depth) * 70);
  const height = (depth + 1) * levelHeight + 60;

  canvas.width = width;
  canvas.height = height;

  ctx.clearRect(0, 0, width, height);

  drawNode(ctx, tree, width / 2, 50, width / 4, nodeRadius, levelHeight);
}

function drawNode(ctx, node, x, y, offset, radius, levelHeight) {
  if (!node) return;

  // Dibujar líneas a los hijos primero
  if (node.left) {
    ctx.beginPath();
    ctx.moveTo(x, y + radius);
    ctx.lineTo(x - offset, y + levelHeight - radius);
    ctx.strokeStyle = 'rgba(124, 92, 252, 0.4)';
    ctx.lineWidth = 2;
    ctx.stroke();
    drawNode(ctx, node.left, x - offset, y + levelHeight, offset / 2, radius, levelHeight);
  }
  if (node.right) {
    ctx.beginPath();
    ctx.moveTo(x, y + radius);
    ctx.lineTo(x + offset, y + levelHeight - radius);
    ctx.strokeStyle = 'rgba(0, 212, 255, 0.4)';
    ctx.lineWidth = 2;
    ctx.stroke();
    drawNode(ctx, node.right, x + offset, y + levelHeight, offset / 2, radius, levelHeight);
  }

  // Dibujar nodo
  const gradient = ctx.createRadialGradient(x, y, 0, x, y, radius);
  const balanceColor = Math.abs(node.balance) <= 1 ? '#7c5cfc' : '#ff4757';
  gradient.addColorStop(0, balanceColor);
  gradient.addColorStop(1, 'rgba(18, 19, 45, 0.9)');

  ctx.beginPath();
  ctx.arc(x, y, radius, 0, Math.PI * 2);
  ctx.fillStyle = gradient;
  ctx.fill();
  ctx.strokeStyle = balanceColor;
  ctx.lineWidth = 2;
  ctx.stroke();

  // Texto del nodo
  ctx.fillStyle = '#f0f0ff';
  ctx.font = 'bold 10px Inter, sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';

  const label = node.key.length > 8 ? node.key.substring(0, 7) + '..' : node.key;
  ctx.fillText(label, x, y - 5);

  // Balance
  ctx.font = '9px Inter, sans-serif';
  ctx.fillStyle = '#a0a3c4';
  ctx.fillText(`h:${node.height} b:${node.balance}`, x, y + 10);
}

function getTreeDepth(node) {
  if (!node) return 0;
  return 1 + Math.max(getTreeDepth(node.left), getTreeDepth(node.right));
}

// ── Traversals ──
async function loadTraversal(type) {
  const container = document.getElementById('traversal-result');
  try {
    let data;
    if (type === 'in-order') data = await api.products.getAll();
    else if (type === 'pre-order') data = await api.products.getPreOrder();
    else data = await api.products.getPostOrder();

    const products = data.products || [];
    container.innerHTML = `
      <div class="glass-panel" style="padding: 12px;">
        <strong style="color: var(--accent-secondary);">${type.toUpperCase()}:</strong>
        <span style="color: var(--text-secondary); font-size: 0.85rem;">
          ${products.map(p => p.nombre).join(' → ')}
        </span>
      </div>`;
  } catch (e) { container.innerHTML = '<p style="color:var(--accent-red)">Error</p>'; }
}

// ── Orders (Queue) ──
async function loadOrders() {
  const container = document.getElementById('orders-list');
  try {
    const data = await api.orders.getPending();
    const orders = data.orders || [];
    if (orders.length === 0) {
      container.innerHTML = '<div class="empty-state"><div class="empty-state__text">Cola vacía — No hay pedidos pendientes</div></div>';
      return;
    }
    container.innerHTML = orders.map((o, i) => `
      <div class="order-card">
        <div class="order-card__header">
          <span><strong>Pedido #${o.id}</strong> ${i === 0 ? '<span class="badge badge-green">Siguiente</span>' : ''}</span>
          <span class="badge badge-orange">${o.estado}</span>
        </div>
        <div style="font-size: 0.85rem; color: var(--text-secondary);">
          Cliente: ${o.usuario_nombre || 'N/A'} · Total: ${formatPrice(o.total)} · ${o.created_at || ''}
        </div>
      </div>
    `).join('');
  } catch (e) { container.innerHTML = '<p style="color:var(--accent-red)">Error al cargar pedidos</p>'; }
}

async function processNextOrder() {
  try {
    const result = await api.orders.processNext();
    showToast(`Pedido #${result.order.id} procesado (dequeue)`, 'success');
    loadOrders();
    loadAdminStats();
  } catch (e) { showToast(e.message || 'No hay pedidos pendientes', 'error'); }
}

// ── Users (Hash) ──
async function loadUsers() {
  try {
    const [usersData, hashInfo] = await Promise.all([api.auth.getUsers(), api.auth.getHashInfo()]);
    document.getElementById('hash-info').innerHTML = `
      <div style="display:flex; gap:16px; flex-wrap:wrap;">
        <span class="badge badge-purple">Capacidad: ${hashInfo.capacidad}</span>
        <span class="badge badge-cyan">Elementos: ${hashInfo.elementos}</span>
        <span class="badge badge-green">Load Factor: ${(hashInfo.load_factor * 100).toFixed(1)}%</span>
        <span class="badge badge-orange">Colisiones: ${hashInfo.colisiones_totales}</span>
      </div>`;

    const tbody = document.getElementById('users-table');
    const users = usersData.users || [];
    tbody.innerHTML = users.map(u => `
      <tr>
        <td>${u.id}</td>
        <td>${u.nombre}</td>
        <td>${u.email}</td>
        <td><span class="badge ${u.rol === 'admin' ? 'badge-purple' : 'badge-cyan'}">${u.rol}</span></td>
      </tr>
    `).join('');
  } catch (e) { console.error(e); }
}
