export const initialData = {
    company: {
      name: "شرکت فناوری پیشرو",
      ceo: "علی محمدی",
      logo: "/logo.png"
    },
    employees: [
      { id: 1, name: "سارا احمدی", role: "مدیر محصول", department: "Product", status: "Active", avatar: "SA" },
      { id: 2, name: "رضا کریمی", role: "توسعه‌دهنده ارشد", department: "Engineering", status: "Active", avatar: "RK" },
      { id: 3, name: "مریم حسینی", role: "طراح UI/UX", department: "Design", status: "On Leave", avatar: "MH" },
      { id: 4, name: "امیر رضایی", role: "مدیر فروش", department: "Sales", status: "Active", avatar: "AR" },
    ],
    projects: [
      { id: 1, name: "پلتفرم تجارت الکترونیک", status: "In Progress", progress: 65, deadline: "2026-10-15", managerId: 1 },
      { id: 2, name: "اپلیکیشن موبایل CRM", status: "Delayed", progress: 40, deadline: "2026-09-30", managerId: 2 },
      { id: 3, name: "سیستم گزارش‌گیری مالی", status: "Completed", progress: 100, deadline: "2026-08-20", managerId: 4 },
    ],
    tasks: [
      { id: 1, title: "بررسی نهایی طرح صفحه پرداخت", projectId: 1, assigneeId: 3, status: "Pending", priority: "High", dueDate: "2026-09-02" },
      { id: 2, title: "رفع باگ لاگین کاربران", projectId: 2, assigneeId: 2, status: "In Progress", priority: "Critical", dueDate: "2026-09-01" },
      { id: 3, title: "تهیه گزارش فروش ماهانه", projectId: null, assigneeId: 4, status: "Overdue", priority: "Medium", dueDate: "2026-08-28" },
    ],
    meetings: [
      { id: 1, title: "جلسه هفتگی تیم فنی", date: "2026-09-01T10:00:00", participants: [1, 2], agenda: "بررسی اسپرینت جدید" },
      { id: 2, title: "ارائه به سرمایه‌گذار", date: "2026-09-05T14:00:00", participants: [1, 4], agenda: "گزارش سه ماهه دوم" },
    ],
    notifications: [
      { id: 1, text: "وظیفه 'رفع باگ لاگین' نزدیک به مهلت است.", type: "warning", read: false, taskId: 2 },
      { id: 2, text: "جلسه با سرمایه‌گذار در ۵ روز آینده برگزار می‌شود.", type: "info", read: false, meetingId: 2 },
    ],
    insights: [
      { id: 1, title: "ریسک تاخیر پروژه CRM", description: "پروژه CRM نسبت به برنامه زمان‌بندی ۱۵٪ عقب است.", severity: "high", category: "Project" },
      { id: 2, title: "افزایش بهره‌وری تیم فروش", description: "تیم فروش این ماه ۲۰٪ رشد داشته است.", severity: "low", category: "Performance" },
    ]
  };