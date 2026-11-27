import React, { createContext, useContext, useReducer } from 'react';
import { initialData } from '../data/mockData';

const AppContext = createContext();

const appReducer = (state, action) => {
  switch (action.type) {
    case 'ADD_TASK':
      return { ...state, tasks: [...state.tasks, { ...action.payload, id: Date.now(), status: 'Pending' }] };
    case 'UPDATE_TASK_STATUS':
      return {
        ...state,
        tasks: state.tasks.map(t => t.id === action.payload.id ? { ...t, status: action.payload.status } : t)
      };
    case 'ADD_PROJECT':
      return { ...state, projects: [...state.projects, { ...action.payload, id: Date.now(), progress: 0 }] };
    case 'ADD_EMPLOYEE':
      return { ...state, employees: [...state.employees, { ...action.payload, id: Date.now(), status: 'Active' }] };
    case 'MARK_NOTIFICATION_READ':
      return {
        ...state,
        notifications: state.notifications.map(n => n.id === action.payload ? { ...n, read: true } : n)
      };
    case 'MARK_ALL_NOTIFICATIONS_READ':
      return {
        ...state,
        notifications: state.notifications.map(n => ({ ...n, read: true }))
      };
    default:
      return state;
  }
};

export const AppProvider = ({ children }) => {
  const [state, dispatch] = useReducer(appReducer, initialData);

  return (
    <AppContext.Provider value={{ state, dispatch }}>
      {children}
    </AppContext.Provider>
  );
};

export const useApp = () => useContext(AppContext);