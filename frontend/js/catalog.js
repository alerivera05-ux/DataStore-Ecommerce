/**
 * Catálogo de Productos — Lógica del frontend
 * Consume el Árbol AVL a través de la API
 */

let allProducts = [];
let cart = JSON.parse(localStorage.getItem('cart') || '[]');

document.addEventListener('DOMContentLoaded', () => {
  loadProducts();
  updateNavbar();
  updateCartCount();
  setupSearch();
});

async function loadProducts() {
  const grid = document.getElementById('product-grid');
  try {
    const data = await api.products.getAll();
    allProducts = data.products || [];
    renderProducts(allProducts);
    loadTreeStats();
    loadCategories();
  } catch (error) {
    grid.innerHTML = `<div class="empty-state"><div class="empty-state__icon">⚠️</div>
      <div class="empty-state__text">Error al cargar productos. Verifica que el servidor esté corriendo.</div></div>`;
  }
}

function renderProducts(products) {
  const grid = document.getElementById('product-grid');
  if (products.length === 0) {
    grid.innerHTML = `<div class="empty-state" style="grid-column: 1/-1;"><div class="empty-state__icon">🔍</div>
      <div class="empty-state__text">No se encontraron productos</div></div>`;
    return;
  }

  grid.innerHTML = products.map(p => `
    <div class="card" data-category="${p.categoria || 'General'}">
      <div class="card__image">${getCategoryEmoji(p.categoria)}</div>
      <span class="card__category">${p.categoria || 'General'}</span>
      <h3 class="card__title">${p.nombre}</h3>
      <p style="font-size: 0.85rem; color: var(--text-secondary); margin: 8px 0; min-height: 40px;">${p.descripcion || ''}</p>
      <div class="card__price">${formatPrice(p.precio)}</div>
      <div class="card__stock ${p.stock > 10 ? 'in-stock' : p.stock > 0 ? 'low-stock' : 'no-stock'}">
        ${p.stock > 0 ? `${p.stock} en stock` : 'Sin stock'}
      </div>
      ${!isAdmin() ? `
      <button class="btn btn-primary btn-sm" style="width: 100%; margin-top: 12px;"
        onclick="addToCart(${p.id}, '${p.nombre.replace(/'/g, "\\'")}', ${p.precio})"
        ${p.stock <= 0 ? 'disabled style="opacity:0.5;width:100%;margin-top:12px;"' : ''}>
        ${p.stock > 0 ? 'Agregar al Carrito' : 'Sin Stock'}
      </button>
      ` : ''}
      ${isAdmin() ? `
        <button class="btn btn-danger btn-sm" style="width: 100%; margin-top: 8px;"
          onclick="deleteProductFromCatalog(${p.id}, '${p.nombre.replace(/'/g, "\\'")}')">
          Eliminar
        </button>
      ` : ''}
    </div>
  `).join('');
}

function setupSearch() {
  const input = document.getElementById('search-input');
  let timeout;
  input.addEventListener('input', () => {
    clearTimeout(timeout);
    timeout = setTimeout(async () => {
      const query = input.value.trim();
      if (query.length === 0) {
        renderProducts(allProducts);
        return;
      }
      try {
        const data = await api.products.search(query);
        renderProducts(data.products || []);
      } catch (e) {
        // Filtro local como fallback
        const filtered = allProducts.filter(p =>
          p.nombre.toLowerCase().includes(query.toLowerCase())
        );
        renderProducts(filtered);
      }
    }, 300);
  });
}

function loadCategories() {
  const categories = [...new Set(allProducts.map(p => p.categoria || 'General'))];
  const container = document.getElementById('filter-buttons');
  categories.forEach(cat => {
    const btn = document.createElement('button');
    btn.className = 'btn btn-secondary btn-sm filter-btn';
    btn.dataset.filter = cat;
    btn.textContent = `${getCategoryEmoji(cat)} ${cat}`;
    btn.addEventListener('click', () => filterByCategory(cat, btn));
    container.appendChild(btn);
  });
}

function filterByCategory(category, btn) {
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');

  if (category === 'all') {
    renderProducts(allProducts);
  } else {
    renderProducts(allProducts.filter(p => (p.categoria || 'General') === category));
  }
}

// Botón "Todos"
document.addEventListener('click', (e) => {
  if (e.target.dataset?.filter === 'all') {
    document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
    e.target.classList.add('active');
    renderProducts(allProducts);
  }
});

async function loadTreeStats() {
  console.log("Cargando estadísticas... Rol:", getUser()?.rol);
  try {
    const info = await api.products.getTreeInfo();
    const statsContainer = document.getElementById('quick-stats');
    if (!statsContainer) return;
    
    if (isAdmin()) {
      console.log("Admin detectado, mostrando todas las estadísticas");
      statsContainer.innerHTML = `
        <div class="stat-card">
          <div class="stat-card__value">${info.total_nodos || 0}</div>
          <div class="stat-card__label">Total Productos</div>
        </div>
        <div class="stat-card">
          <div class="stat-card__value">${info.altura || 0}</div>
          <div class="stat-card__label">Altura Árbol AVL</div>
        </div>
        <div class="stat-card">
          <div class="stat-card__value">${info.balance_raiz || 0}</div>
          <div class="stat-card__label">Balance Estructura</div>
        </div>
      `;
    } else {
      console.log("Cliente detectado, mostrando vista simplificada");
      statsContainer.innerHTML = `
        <div class="stat-card" style="grid-column: 1 / -1; max-width: 400px; margin: 0 auto;">
          <div class="stat-card__value">${info.total_nodos || 0}</div>
          <div class="stat-card__label">Productos Disponibles</div>
        </div>
      `;
    }
    statsContainer.style.display = 'grid';
  } catch (e) { 
    console.error("Error al cargar estadísticas:", e);
  }
}

function addToCart(id, nombre, precio) {
  const existing = cart.find(item => item.id === id);
  if (existing) {
    existing.cantidad += 1;
  } else {
    cart.push({ id, nombre, precio, cantidad: 1 });
  }
  localStorage.setItem('cart', JSON.stringify(cart));
  updateCartCount();
  showToast(`${nombre} agregado al carrito`, 'success');
}

function updateCartCount() {
  if (isAdmin()) return; // Admin no tiene carrito
  const countEl = document.getElementById('cart-count');
  const total = cart.reduce((sum, item) => sum + item.cantidad, 0);
  if (countEl) {
    countEl.textContent = total;
    countEl.style.display = total > 0 ? 'inline' : 'none';
  }
}

function updateNavbar() {
  const user = getUser();
  const actions = document.getElementById('nav-actions');
  const adminLink = document.getElementById('nav-admin-link');

  if (user) {
    // Ocultar link de carrito para admin
    const cartLink = document.getElementById('nav-cart-link');
    if (user.rol === 'admin' && cartLink) {
      cartLink.style.display = 'none';
    }

    actions.innerHTML = `
      <div style="display: flex; align-items: center; gap: 12px;">
        <span style="font-size: 0.85rem; color: var(--text-secondary);">Hola, <strong>${user.nombre}</strong></span>
        <a href="/profile.html" class="navbar__link" style="font-size: 0.85rem;">Mi Perfil</a>
        <button class="btn btn-secondary btn-sm" onclick="logout()">Salir</button>
      </div>
    `;
    if (user.rol === 'admin' && adminLink) {
      adminLink.style.display = 'block';
    }
  }
}
async function deleteProductFromCatalog(id, nombre) {
  if (!confirm(`¿Estás seguro de que deseas eliminar "${nombre}"?`)) return;

  try {
    await api.products.delete(id);
    showToast(`Producto "${nombre}" eliminado correctamente`, 'success');
    // Recargar productos
    await loadProducts();
  } catch (error) {
    showToast(`Error al eliminar producto: ${error.message}`, 'error');
  }
}
