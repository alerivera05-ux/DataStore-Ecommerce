/**
 * Perfil de Usuario — Lógica del frontend
 */

document.addEventListener('DOMContentLoaded', () => {
  if (!isLoggedIn()) {
    window.location.href = '/login.html';
    return;
  }
  
  loadProfile();
  updateNavbar();
  updateCartCount();
  setupForm();
});

async function loadProfile() {
  try {
    const user = await api.auth.getMe();
    
    // Actualizar sidebar
    document.getElementById('display-name').textContent = user.nombre;
    document.getElementById('display-email').textContent = user.email;
    document.getElementById('display-role').textContent = user.rol;
    
    if (user.created_at) {
      const date = new Date(user.created_at);
      document.getElementById('display-date').textContent = date.toLocaleDateString('es-BO', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      });
    }

    // Llenar formulario
    document.getElementById('nombre').value = user.nombre;
    document.getElementById('email').value = user.email;
    
    // Inicial del usuario como avatar
    const initial = user.nombre ? user.nombre.charAt(0).toUpperCase() : 'U';
    document.getElementById('avatar-icon').textContent = initial;
    
  } catch (error) {
    showToast('Error al cargar perfil', 'error');
  }
}

function setupForm() {
  const form = document.getElementById('profile-form');
  const btnSave = document.getElementById('btn-save');

  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const nombre = document.getElementById('nombre').value;
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;

    const updateData = { nombre, email };
    if (password) {
      if (password.length < 6) {
        showToast('La contraseña debe tener al menos 6 caracteres', 'error');
        return;
      }
      updateData.password = password;
    }

    btnSave.disabled = true;
    btnSave.textContent = 'Guardando...';

    try {
      const response = await api.auth.updateMe(updateData);
      
      // Actualizar localStorage con nuevos datos (excepto el token si no cambió el email)
      localStorage.setItem('user', JSON.stringify(response.user));
      
      showToast('Perfil actualizado correctamente', 'success');
      
      // Si el email cambió, puede que el token sea inválido o necesite refrescarse 
      // Pero en nuestra implementación el 'sub' es el email. 
      // El AuthService.update_profile ya maneja el cambio en la tabla hash.
      
      setTimeout(() => {
        window.location.reload();
      }, 1000);
      
    } catch (error) {
      showToast(error.message, 'error');
    } finally {
      btnSave.disabled = false;
      btnSave.textContent = 'Guardar Cambios';
    }
  });
}

function updateCartCount() {
  const cart = JSON.parse(localStorage.getItem('cart') || '[]');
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
    actions.innerHTML = `
      <div style="display: flex; align-items: center; gap: 12px;">
        <a href="/profile.html" class="navbar__link" style="font-size: 0.85rem;">Mi Perfil</a>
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
