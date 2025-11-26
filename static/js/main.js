// ========================================
// Bus Ticket Reservation System - Main JS
// ========================================

// API Base URL
const API_BASE_URL = window.location.origin + '/api';

// Authentication State
let authToken = localStorage.getItem('authToken');
let currentUser = JSON.parse(localStorage.getItem('currentUser') || 'null');

// ========================================
// Initialize App
// ========================================
document.addEventListener('DOMContentLoaded', function () {
    updateAuthUI();
    setupEventListeners();
});

// ========================================
// Authentication UI Update
// ========================================
function updateAuthUI() {
    const authSection = document.getElementById('authSection');
    const userSection = document.getElementById('userSection');
    const userName = document.getElementById('userName');

    if (authToken && currentUser) {
        if (authSection) authSection.style.display = 'none';
        if (userSection) userSection.style.display = 'flex';
        if (userName) userName.textContent = `Hi, ${currentUser.username}`;
    } else {
        if (authSection) authSection.style.display = 'flex';
        if (userSection) userSection.style.display = 'none';
    }
}

// ========================================
// Event Listeners
// ========================================
function setupEventListeners() {
    // Login link
    const loginLink = document.getElementById('loginLink');
    if (loginLink) {
        loginLink.addEventListener('click', function (e) {
            e.preventDefault();
            showLoginModal();
        });
    }

    // Register link
    const registerLink = document.getElementById('registerLink');
    if (registerLink) {
        registerLink.addEventListener('click', function (e) {
            e.preventDefault();
            showRegisterModal();
        });
    }

    // Logout button
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', function (e) {
            e.preventDefault();
            logout();
        });
    }

    // My Bookings link
    const myBookingsLink = document.getElementById('myBookingsLink');
    if (myBookingsLink) {
        myBookingsLink.addEventListener('click', function (e) {
            e.preventDefault();
            if (!authToken) {
                showAlert('Please login to view your bookings', 'error');
                showLoginModal();
            } else {
                window.location.href = '/my-bookings.html';
            }
        });
    }
}

// ========================================
// Login Modal
// ========================================
function showLoginModal() {
    const modalHTML = `
        <div class="modal-overlay" id="loginModal">
            <div class="modal-content" style="max-width: 450px; margin: 100px auto; background: white; padding: 2rem; border-radius: 1rem; box-shadow: var(--shadow-2xl);">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem;">
                    <h2 style="margin: 0;">Login</h2>
                    <button onclick="closeModal('loginModal')" style="background: none; border: none; font-size: 1.5rem; cursor: pointer;">&times;</button>
                </div>
                <form id="loginForm">
                    <div class="form-group">
                        <label class="form-label">Username</label>
                        <input type="text" class="form-control" id="loginUsername" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Password</label>
                        <input type="password" class="form-control" id="loginPassword" required>
                    </div>
                    <div id="loginError" class="alert alert-error" style="display: none;"></div>
                    <button type="submit" class="btn btn-primary btn-lg" style="width: 100%;">Login</button>
                    <p style="text-align: center; margin-top: 1rem;">
                        Don't have an account? <a href="#" onclick="closeModal('loginModal'); showRegisterModal(); return false;">Sign up</a>
                    </p>
                </form>
            </div>
        </div>
    `;

    document.getElementById('modalContainer').innerHTML = modalHTML;

    document.getElementById('loginForm').addEventListener('submit', async function (e) {
        e.preventDefault();
        await handleLogin();
    });
}

async function handleLogin() {
    const username = document.getElementById('loginUsername').value;
    const password = document.getElementById('loginPassword').value;
    const errorDiv = document.getElementById('loginError');

    try {
        const response = await fetch(`${API_BASE_URL}/auth/login/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ username, password })
        });

        const data = await response.json();

        if (response.ok) {
            // Store auth token and user data
            localStorage.setItem('authToken', data.access);
            localStorage.setItem('currentUser', JSON.stringify(data.user));
            authToken = data.access;
            currentUser = data.user;

            closeModal('loginModal');
            updateAuthUI();
            showAlert('Login successful!', 'success');

            // Reload page if on booking-related pages
            if (window.location.pathname.includes('booking') || window.location.pathname.includes('search')) {
                location.reload();
            }
        } else {
            errorDiv.textContent = data.error || 'Login failed. Please check your credentials.';
            errorDiv.style.display = 'block';
        }
    } catch (error) {
        errorDiv.textContent = 'An error occurred. Please try again.';
        errorDiv.style.display = 'block';
    }
}

// ========================================
// Register Modal
// ========================================
function showRegisterModal() {
    const modalHTML = `
        <div class="modal-overlay" id="registerModal">
            <div class="modal-content" style="max-width: 500px; margin: 50px auto; background: white; padding: 2rem; border-radius: 1rem; box-shadow: var(--shadow-2xl); max-height: 90vh; overflow-y: auto;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem;">
                    <h2 style="margin: 0;">Sign Up</h2>
                    <button onclick="closeModal('registerModal')" style="background: none; border: none; font-size: 1.5rem; cursor: pointer;">&times;</button>
                </div>
                <form id="registerForm">
                    <div class="form-group">
                        <label class="form-label">Username</label>
                        <input type="text" class="form-control" id="regUsername" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Email</label>
                        <input type="email" class="form-control" id="regEmail" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">First Name</label>
                        <input type="text" class="form-control" id="regFirstName" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Last Name</label>
                        <input type="text" class="form-control" id="regLastName" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Phone Number</label>
                        <input type="tel" class="form-control" id="regPhone" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Password</label>
                        <input type="password" class="form-control" id="regPassword" required>
                    </div>
                    <div class="form-group">
                        <label class="form-label">Confirm Password</label>
                        <input type="password" class="form-control" id="regPassword2" required>
                    </div>
                    <div id="registerError" class="alert alert-error" style="display: none;"></div>
                    <button type="submit" class="btn btn-primary btn-lg" style="width: 100%;">Sign Up</button>
                    <p style="text-align: center; margin-top: 1rem;">
                        Already have an account? <a href="#" onclick="closeModal('registerModal'); showLoginModal(); return false;">Login</a>
                    </p>
                </form>
            </div>
        </div>
    `;

    document.getElementById('modalContainer').innerHTML = modalHTML;

    document.getElementById('registerForm').addEventListener('submit', async function (e) {
        e.preventDefault();
        await handleRegister();
    });
}

async function handleRegister() {
    const username = document.getElementById('regUsername').value;
    const email = document.getElementById('regEmail').value;
    const firstName = document.getElementById('regFirstName').value;
    const lastName = document.getElementById('regLastName').value;
    const phone = document.getElementById('regPhone').value;
    const password = document.getElementById('regPassword').value;
    const password2 = document.getElementById('regPassword2').value;
    const errorDiv = document.getElementById('registerError');

    if (password !== password2) {
        errorDiv.textContent = 'Passwords do not match!';
        errorDiv.style.display = 'block';
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/auth/register/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                username,
                email,
                first_name: firstName,
                last_name: lastName,
                phone_number: phone,
                password,
                password2
            })
        });

        const data = await response.json();

        if (response.ok) {
            // Store auth token and user data
            localStorage.setItem('authToken', data.access);
            localStorage.setItem('currentUser', JSON.stringify(data.user));
            authToken = data.access;
            currentUser = data.user;

            closeModal('registerModal');
            updateAuthUI();
            showAlert('Registration successful! Welcome to BusBooker!', 'success');
        } else {
            const errorMessage = Object.values(data).flat().join(', ');
            errorDiv.textContent = errorMessage || 'Registration failed. Please try again.';
            errorDiv.style.display = 'block';
        }
    } catch (error) {
        errorDiv.textContent = 'An error occurred. Please try again.';
        errorDiv.style.display = 'block';
    }
}

// ========================================
// Logout
// ========================================
function logout() {
    localStorage.removeItem('authToken');
    localStorage.removeItem('currentUser');
    authToken = null;
    currentUser = null;
    updateAuthUI();
    showAlert('Logged out successfully', 'info');

    // Redirect to home if on protected pages
    if (window.location.pathname.includes('booking') || window.location.pathname.includes('my-')) {
        window.location.href = '/';
    }
}

// ========================================
// Modal Helper
// ========================================
function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.remove();
    }
}

// ========================================
// Alert Helper
// ========================================
function showAlert(message, type = 'info') {
    const alertHTML = `
        <div class="alert alert-${type}" style="position: fixed; top: 80px; right: 20px; z-index: 10000; min-width: 300px; animation: slideIn 0.3s ease-out;" id="tempAlert">
            ${message}
        </div>
    `;

    const alertDiv = document.createElement('div');
    alertDiv.innerHTML = alertHTML;
    document.body.appendChild(alertDiv);

    setTimeout(() => {
        const alert = document.getElementById('tempAlert');
        if (alert) {
            alert.style.animation = 'fadeOut 0.3s ease-out';
            setTimeout(() => alert.remove(), 300);
        }
    }, 3000);
}

// ========================================
// API Helper
// ========================================
async function apiCall(endpoint, method = 'GET', body = null, requiresAuth = false) {
    const headers = {
        'Content-Type': 'application/json',
    };

    if (requiresAuth && authToken) {
        headers['Authorization'] = `Bearer ${authToken}`;
    }

    const options = {
        method,
        headers
    };

    if (body) {
        options.body = JSON.stringify(body);
    }

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, options);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || data.detail || 'API request failed');
        }

        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ========================================
// Utility Functions
// ========================================
function formatCurrency(amount) {
    return '₹' + parseFloat(amount).toFixed(2);
}

function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-IN', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

function formatTime(timeString) {
    const [hours, minutes] = timeString.split(':');
    const hour = parseInt(hours);
    const ampm = hour >= 12 ? 'PM' : 'AM';
    const displayHour = hour % 12 || 12;
    return `${displayHour}:${minutes} ${ampm}`;
}

// Add fadeOut animation
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeOut {
        from { opacity: 1; transform: translateX(0); }
        to { opacity: 0; transform: translateX(20px); }
    }
    .modal-overlay {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.5);
        z-index: 9999;
        backdrop-filter: blur(5px);
    }
`;
document.head.appendChild(style);
