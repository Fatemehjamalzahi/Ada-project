import React, { useState } from 'react';
import { useApp } from '../context/AppContext';
import { Plus, Filter, Search } from 'lucide-react';
import { Link } from 'react-router-dom';

const Tasks = () => {
  const { state } = useApp();
  const [filter, setFilter] = useState('All');

  const filteredTasks = state.tasks.filter(task => 
    filter === 'All' ? true : task.status === filter
  );

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-slate-800">مدیریت وظایف</h2>
        <Link to="/tasks/new" className="bg-primary-600 text-white px-4 py-2 rounded-lg flex items-center gap-2 hover:bg-primary-700 transition-colors">
          <Plus size={18} />
          <span>وظیفه جدید</span>
        </Link>
      </div>

      {/* Filters */}
      <div className="flex gap-4 bg-white p-4 rounded-xl border border-slate-100">
        <div className="relative flex-1 max-w-md">
          <Search className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400" size={18} />
          <input type="text" placeholder="جستجوی وظیفه..." className="w-full pl-4 pr-10 py-2 bg-slate-50 border border-slate-200 rounded-lg text-sm" />
        </div>
        <select 
          className="bg-slate-50 border border-slate-200 rounded-lg px-4 py-2 text-sm"
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
        >
          <option value="All">همه وضعیت‌ها</option>
          <option value="Pending">در انتظار</option>
          <option value="In Progress">در حال انجام</option>
          <option value="Completed">تکمیل شده</option>
          <option value="Overdue">عقب‌افتاده</option>
        </select>
      </div>

      {/* Task List */}
      <div className="bg-white rounded-xl border border-slate-100 shadow-sm overflow-hidden">
        <table className="w-full text-right">
          <thead className="bg-slate-50 border-b border-slate-100">
            <tr>
              <th className="px-6 py-4 text-sm font-medium text-slate-500">عنوان وظیفه</th>
              <th className="px-6 py-4 text-sm font-medium text-slate-500">اولویت</th>
              <th className="px-6 py-4 text-sm font-medium text-slate-500">مهلت</th>
              <th className="px-6 py-4 text-sm font-medium text-slate-500">وضعیت</th>
              <th className="px-6 py-4 text-sm font-medium text-slate-500">عملیات</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {filteredTasks.map(task => (
              <tr key={task.id} className="hover:bg-slate-50 transition-colors">
                <td className="px-6 py-4">
                  <p className="font-medium text-slate-800">{task.title}</p>
                </td>
                <td className="px-6 py-4">
                  <span className={`px-2 py-1 rounded text-xs font-medium ${
                    task.priority === 'Critical' ? 'bg-red-100 text-red-700' :
                    task.priority === 'High' ? 'bg-amber-100 text-amber-700' :
                    'bg-blue-100 text-blue-700'
                  }`}>
                    {task.priority}
                  </span>
                </td>
                <td className="px-6 py-4 text-sm text-slate-600">{task.dueDate}</td>
                <td className="px-6 py-4">
                  <span className={`px-2 py-1 rounded-full text-xs ${
                    task.status === 'Completed' ? 'bg-green-100 text-green-700' :
                    task.status === 'Overdue' ? 'bg-red-100 text-red-700' :
                    'bg-slate-100 text-slate-700'
                  }`}>
                    {task.status}
                  </span>
                </td>
                <td className="px-6 py-4">
                  <button className="text-slate-400 hover:text-primary-600">ویرایش</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {filteredTasks.length === 0 && (
          <div className="p-8 text-center text-slate-500">
            هیچ وظیفه‌ای با این مشخصات یافت نشد.
          </div>
        )}
      </div>
    </div>
  );
};

export default Tasks;