import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useApp } from '../context/AppContext';

const AddTask = () => {
  const navigate = useNavigate();
  const { dispatch } = useApp();
  const [formData, setFormData] = useState({
    title: '',
    priority: 'Medium',
    dueDate: '',
    assigneeId: ''
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    dispatch({ type: 'ADD_TASK', payload: formData });
    navigate('/tasks');
  };

  return (
    <div className="max-w-2xl mx-auto">
      <h2 className="text-2xl font-bold text-slate-800 mb-6">ایجاد وظیفه جدید</h2>
      <form onSubmit={handleSubmit} className="bg-white p-6 rounded-xl border border-slate-100 shadow-sm space-y-4">
        <div>
          <label className="block text-sm font-medium text-slate-700 mb-1">عنوان وظیفه</label>
          <input 
            required
            type="text" 
            className="w-full p-3 border border-slate-200 rounded-lg focus:ring-2 focus:ring-primary-500 outline-none"
            value={formData.title}
            onChange={e => setFormData({...formData, title: e.target.value})}
          />
        </div>
        
        <div className="grid grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">اولویت</label>
            <select 
              className="w-full p-3 border border-slate-200 rounded-lg"
              value={formData.priority}
              onChange={e => setFormData({...formData, priority: e.target.value})}
            >
              <option value="Low">کم</option>
              <option value="Medium">متوسط</option>
              <option value="High">بالا</option>
              <option value="Critical">بحرانی</option>
            </select>
          </div>
          <div>
            <label className="block text-sm font-medium text-slate-700 mb-1">مهلت انجام</label>
            <input 
              required
              type="date" 
              className="w-full p-3 border border-slate-200 rounded-lg"
              value={formData.dueDate}
              onChange={e => setFormData({...formData, dueDate: e.target.value})}
            />
          </div>
        </div>

        <div className="flex justify-end gap-3 mt-6">
          <button 
            type="button"
            onClick={() => navigate('/tasks')}
            className="px-6 py-2 border border-slate-200 rounded-lg text-slate-600 hover:bg-slate-50"
          >
            انصراف
          </button>
          <button 
            type="submit"
            className="px-6 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
          >
            ذخیره وظیفه
          </button>
        </div>
      </form>
    </div>
  );
};

export default AddTask;