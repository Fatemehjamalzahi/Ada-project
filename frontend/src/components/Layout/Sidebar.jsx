import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, CheckSquare, FolderKanban, Users, Calendar, Bell, BrainCircuit, FileText, Handshake, DollarSign, BarChart3, Settings, Mic } from 'lucide-react';

const menuItems = [
  { name: 'داشبورد', icon: LayoutDashboard, path: '/' },
  { name: 'وظایف', icon: CheckSquare, path: '/tasks' },
  { name: 'پروژه‌ها', icon: FolderKanban, path: '/projects' },
  { name: 'کارکنان', icon: Users, path: '/employees' },
  { name: 'جلسات', icon: Calendar, path: '/meetings' },
  { name: 'اعلان‌ها', icon: Bell, path: '/notifications' },
  { name: 'بینش هوشمند', icon: BrainCircuit, path: '/insights' },
  { name: 'اسناد', icon: FileText, path: '/documents' },
  { name: 'مشتریان', icon: Handshake, path: '/crm' },
  { name: 'مالی', icon: DollarSign, path: '/finance' },
  { name: 'شاخص‌ها', icon: BarChart3, path: '/kpi' },
  { name: 'تنظیمات', icon: Settings, path: '/settings' },
];

const Sidebar = () => { // اینجا اصلاح شد: حذف فاصله اضافی
  return (
    <div className="w-64 bg-white h-screen fixed right-0 top-0 border-l border-slate-200 flex flex-col shadow-sm z-20 hidden md:flex">
      <div className="p-6 border-b border-slate-100">
        <h1 className="text-xl font-bold text-slate-800 flex items-center gap-2">
          <BrainCircuit className="text-primary-600" />
          دستیار مدیرعامل
        </h1>
      </div>
      
      <nav className="flex-1 overflow-y-auto p-4 space-y-1">
        {menuItems.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-3 rounded-lg transition-colors ${
                isActive 
                  ? 'bg-primary-50 text-primary-700 font-medium' 
                  : 'text-slate-600 hover:bg-slate-50 hover:text-slate-900'
              }`
            }
          >
            <item.icon size={20} />
            <span>{item.name}</span>
          </NavLink>
        ))}
      </nav>

      <div className="p-4 border-t border-slate-100">
        <button className="w-full flex items-center justify-center gap-2 bg-slate-900 text-white py-3 rounded-lg hover:bg-slate-800 transition-colors">
          <Mic size={18} />
          <span>دستیار صوتی</span>
        </button>
      </div>
    </div>
  );
};

export default Sidebar;