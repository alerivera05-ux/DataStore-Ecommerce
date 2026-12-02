/**
 * API Client — Wrapper para comunicación con FastAPI
 */

const API_BASE = '/api';

const api = {
  /**
   * Realiza una petición HTTP a la API.
   */
  async request(endpoint, options = {}) {
    const url = `${API_BASE}${endpoint}`;
    const config = {
      headers: { 'Content-Type': 'application/json', ...options.headers },
      ...options,
    };

    // Agregar token si existe
    const token = localStorage.getItem('token');
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`;
    }

    try {
      const response = await fetch(url, config);
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || 'Error en la petición');
      }
      return data;
    } catch (error) {
      console.error(`API Error [${endpoint}]:`, error);
      throw error;
    }
  },

  get(endpoint) {
    return this.request(endpoint, { method: 'GET' });
  },

  post(endpoint, body) {
    return this.request(endpoint, { method: 'POST', body: JSON.stringify(body) });
  },

  put(endpoint, body) {
    return this.request(endpoint, { method: 'PUT', body: JSON.stringify(body) });
  },

  delete(endpoint) {
    return this.request(endpoint, { method: 'DELETE' });
  },

  // ── Gestión de Productos ──
  products: {
    getAll: () => api.get('/products/'),
    getById: (id) => api.get(`/products/${id}`),
    search: (query) => api.get(`/products/search?q=${encodeURIComponent(query)}`),
    searchRange: (min, max) => api.get(`/products/range/${min}/${max}`),
    create: (data) => api.post('/products/', data),
    update: (id, data) => api.put(`/products/${id}`, data),
    delete: (id) => api.delete(`/products/${id}`),
    getTreeInfo: () => api.get('/products/tree-info'),
    getTreeStructure: () => api.get('/products/tree-structure'),
    getPreOrder: () => api.get('/products/pre-order'),
    getPostOrder: () => api.get('/products/post-order'),
  },

  // ── Gestión de Usuarios ──
  auth: {
    register: (data) => api.post('/auth/register', data),
    login: (data) => api.post('/auth/login', data),
    verify: (token) => api.get(`/auth/verify/${token}`),
    getUsers: () => api.get('/auth/users'),
    getHashInfo: () => api.get('/auth/hash-info'),
    getMe: () => api.get('/auth/me'),
    updateMe: (data) => api.put('/auth/me', data),
  },

  // ── Gestión de Pedidos ──
  orders: {
    create: (data, email) => api.post(`/orders/?user_email=${encodeURIComponent(email)}`, data),
    getPending: () => api.get('/orders/pending'),
    processNext: () => api.post('/orders/process', {}),
    peekNext: () => api.get('/orders/next'),
    getAll: () => api.get('/orders/all'),
    getQueueInfo: () => api.get('/orders/queue-info'),
  },
};

/**
 * Toast notification system
 */
function showToast(message, type = 'info', duration = 3000) {
  let container = document.querySelector('.toast-container');
  if (!container) {
    container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
  }

  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.textContent = message;
  container.appendChild(toast);

  setTimeout(() => {
    toast.style.opacity = '0';
    toast.style.transform = 'translateX(100px)';
    setTimeout(() => toast.remove(), 300);
  }, duration);
}

/**
 * Utilidades de autenticación
 */
function getUser() {
  const userData = localStorage.getItem('user');
  return userData ? JSON.parse(userData) : null;
}

function isLoggedIn() {
  return !!localStorage.getItem('token');
}

function isAdmin() {
  const user = getUser();
  return user && user.rol === 'admin';
}

function logout() {
  localStorage.removeItem('token');
  localStorage.removeItem('user');
  window.location.href = '/login.html';
}

/**
 * Formatea precio en Bolivianos
 */
function formatPrice(price) {
  return `Bs. ${parseFloat(price).toFixed(2)}`;
}

/**
 * Emoji por categoría
 */
function getCategoryEmoji(category) {
  return ''; // Desactivar emojis para una vista más profesional
}
