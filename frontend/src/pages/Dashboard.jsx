import React from 'react';
import { useApp } from '../context/AppContext';
import { AlertCircle, CheckCircle, Clock, TrendingUp, Users, FolderOpen } from 'lucide-react';
import { Link } from 'react-router-dom';

const StatCard = ({ title, value, icon: Icon, color, trend }) => (
  <div className="bg-white p-6 rounded-xl border border-slate-100 shadow-sm">
    <div className="flex justify-between items-start">
      <div>
        <p className="text-slate-500 text-sm mb-1">{title}</p>
        <h3 className="text-2xl font-bold text-slate-800">{value}</h3>
      </div>
      <div className={`p-3 rounded-lg ${color}`}>
        <Icon size={20} className="text-white" />
      </div>
    </div>
    {trend && <p className="text-xs text-green-600 mt-2 flex items-center gap-1"><TrendingUp size={12}/> {trend}</p>}
  </div>
);

const Dashboard = () => {
  const { state } = useApp();
  
  const activeProjects = state.projects.filter(p => p.status === 'In Progress').length;
  const pendingTasks = state.tasks.filter(t => t.status !== 'Completed').length;
  const overdueTasks = state.tasks.filter(t => t.status === 'Overdue').length;

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-slate-800">داشبورد مدیریتی</h2>
        <span className="text-sm text-slate-500">{new Date().toLocaleDateString('fa-IR')}</span>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard title="پروژه‌های فعال" value={activeProjects} icon={FolderOpen} color="bg-blue-500" />
        <StatCard title="وظایف در انتظار" value={pendingTasks} icon={Clock} color="bg-amber-500" />
        <StatCard title="وظایف عقب‌افتاده" value={overdueTasks} icon={AlertCircle} color="bg-red-500" />
        <StatCard title="کارکنان فعال" value={state.employees.length} icon={Users} color="bg-emerald-500" trend="+2 نفر این ماه" />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Important Tasks */}
        <div className="lg:col-span-2 bg-white rounded-xl border border-slate-100 shadow-sm p-6">
          <div className="flex justify-between items-center mb-4">
            <h3 className="font-bold text-slate-800">وظایف مهم و فوری</h3>
            <Link to="/tasks" className="text-sm text-primary-600 hover:underline">مشاهده همه</Link>
          </div>
          <div className="space-y-3">
            {state.tasks.slice(0, 3).map(task => (
              <div key={task.id} className="flex items-center justify-between p-3 bg-slate-50 rounded-lg border border-slate-100">
                <div className="flex items-center gap-3">
                  <div className={`w-2 h-2 rounded-full ${task.priority === 'Critical' ? 'bg-red-500' : 'bg-amber-500'}`} />
                  <span className="text-sm font-medium text-slate-700">{task.title}</span>
                </div>
                <span className="text-xs text-slate-500 bg-white px-2 py-1 rounded border border-slate-200">
                  {task.dueDate}
                </span>
              </div>
            ))}
          </div>
        </div>

        {/* AI Insights */}
        <div className="bg-gradient-to-br from-slate-900 to-slate-800 rounded-xl shadow-sm p-6 text-white">
          <div className="flex items-center gap-2 mb-4">
            <AlertCircle className="text-amber-400" size={20} />
            <h3 className="font-bold">بینش هوشمند سیستم</h3>
          </div>
          <div className="space-y-4">
            {state.insights.map(insight => (
              <div key={insight.id} className="bg-white/10 p-3 rounded-lg backdrop-blur-sm">
                <p className="text-sm font-medium mb-1">{insight.title}</p>
                <p className="text-xs text-slate-300 leading-relaxed">{insight.description}</p>
              </div>
            ))}
          </div>
          <Link to="/insights" className="block mt-4 text-center text-sm text-primary-400 hover:text-primary-300">
            مشاهده تمام تحلیل‌ها
          </Link>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;