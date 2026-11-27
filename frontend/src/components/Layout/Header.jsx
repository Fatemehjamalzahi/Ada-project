import React from 'react';
import { Bell, Search, Menu } from 'lucide-react';
import { useApp } from '../../context/AppContext';

const Header = ({ toggleSidebar }) => {
  const { state } = useApp();
  const unreadCount = state.notifications.filter(n => !n.read).length;

  return (
    <header className="h-16 bg-white border-b border-slate-200 flex items-center justify-between px-6 sticky top-0 z-10">
      <div className="flex items-center gap-4">
        <button onClick={toggleSidebar} className="md:hidden p-2 hover:bg-slate-100 rounded-lg">
          <Menu size={24} />
        </button>
        <div className="relative hidden sm:block">
          <Search className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
          <input 
            type="text" 
            placeholder="جستجو در وظایف، پروژه‌ها..." 
            className="pl-4 pr-10 py-2 bg-slate-50 border border-slate-200 rounded-lg w-64 focus:outline-none focus:ring-2 focus:ring-primary-500 text-sm"
          />
        </div>
      </div>

      <div className="flex items-center gap-4">
        <div className="relative cursor-pointer">
          <Bell size={20} className="text-slate-600" />
          {unreadCount > 0 && (
            <span className="absolute -top-1 -right-1 bg-red-500 text-white text-[10px] w-4 h-4 flex items-center justify-center rounded-full">
              {unreadCount}
            </span>
          )}
        </div>
        <div className="flex items-center gap-3 border-r border-slate-200 pr-4">
          <div className="text-left hidden sm:block">
            <p className="text-sm font-medium text-slate-900">{state.company.ceo}</p>
            <p className="text-xs text-slate-500">مدیرعامل</p>
          </div>
          <div className="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center text-primary-700 font-bold">
            AM
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;