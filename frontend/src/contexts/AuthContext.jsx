import { createContext, useContext, useState, useEffect } from 'react';
import { get as getItem, set as setItem, del as removeItem } from 'idb-keyval';
import api from '../services/api';

const AuthContext = createContext();

export function AuthProvider({ children }) {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    checkAuth();
  }, []);

  const checkAuth = async () => {
    try {
      const token = await getItem('access_token');
      if (token) {
        api.defaults.headers.common['Authorization'] = `Bearer ${token}`;
        const response = await api.get('/api/auth/users/me/');
        setUser(response.data);
      }
    } catch (error) {
      await removeItem('access_token');
      await removeItem('refresh_token');
    } finally {
      setLoading(false);
    }
  };

  const login = async (username, password) => {
    const response = await api.post('/api/auth/users/login/', { username, password });
    const { access, refresh, user } = response.data;
    
    await setItem('access_token', access);
    await setItem('refresh_token', refresh);
    api.defaults.headers.common['Authorization'] = `Bearer ${access}`;
    setUser(user);
    return user;
  };

  const logout = async () => {
    try {
      await api.post('/api/auth/users/logout/');
    } catch (error) {
      // Ignore errors
    }
    await removeItem('access_token');
    await removeItem('refresh_token');
    delete api.defaults.headers.common['Authorization'];
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, login, logout, loading }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
}

