import { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import { Chrono } from 'react-chrono';
import { Search, Loader2, History, ExternalLink, AlertCircle, Trash2, Clock } from 'lucide-react';

function App() {
  const inputRef = useRef<HTMLInputElement>(null);
  const [activeUrl, setActiveUrl] = useState('');
  const [loading, setLoading] = useState(false);
  const [events, setEvents] = useState<any[]>([]);
  const [error, setError] = useState('');
  const [history, setHistory] = useState<string[]>([]);

  // Đọc lịch sử vĩnh viễn
  useEffect(() => {
    const saved = localStorage.getItem('wiki_history_v8_final');
    if (saved) setHistory(JSON.parse(saved));
  }, []);

  const handleFetch = async (targetUrl?: string) => {
    // 1. LẤY URL VÀ RESET TRẠNG THÁI NGAY LẬP TỨC
    const finalUrl = (targetUrl || inputRef.current?.value || '').trim();
    if (!finalUrl) return;

    // ÉP BUỘC RESET ĐỂ TRÁNH KẸT LUỒNG
    setLoading(true);
    setError('');
    setEvents([]); 

    console.log("Starting fetch for:", finalUrl);

    try {
      // Dùng 127.0.0.1 để ổn định nhất trên Windows
      const response = await axios.get(`http://127.0.0.1:8000/api/extract-timeline`, {
        params: { url: finalUrl },
        timeout: 30000 // Thêm timeout để tránh kẹt mãi mãi
      });
      
      const serverData = response.data;
      if (serverData.events && serverData.events.length > 0) {
        setEvents(serverData.events);
        const validatedUrl = serverData.url || finalUrl;
        setActiveUrl(validatedUrl);
        
        // Cập nhật lịch sử
        const current = JSON.parse(localStorage.getItem('wiki_history_v8_final') || '[]');
        const updated = [validatedUrl, ...current.filter((h: any) => h !== validatedUrl)].slice(0, 5);
        setHistory(updated);
        localStorage.setItem('wiki_history_v8_final', JSON.stringify(updated));
        
        if (!targetUrl && inputRef.current) inputRef.current.value = '';
      } else {
        setError('Không tìm thấy sự kiện nào trong bài viết.');
      }
    } catch (err: any) {
      console.error("Fetch error:", err);
      setError('Lỗi kết nối Backend hoặc link không hợp lệ.');
    } finally {
      // LUÔN LUÔN NHẢ LOADING ĐỂ LINK SAU CÓ THỂ CHẠY
      setLoading(false);
      console.log("Fetch finished.");
    }
  };

  return (
    <div className="min-h-screen bg-[#0f172a] text-slate-200 p-8 font-sans">
      <div className="fixed inset-0 pointer-events-none -z-10">
        <div className="absolute top-[-10%] left-[-10%] w-full h-full bg-blue-600/5 blur-[120px] rounded-full" />
      </div>

      <div className="max-w-5xl mx-auto">
        <header className="mb-16 text-center pt-10">
          <h1 className="text-4xl md:text-7xl font-black mb-12 tracking-tighter">
            WIKI <span className="text-blue-500 underline decoration-blue-500/30">TIMELINE</span>
          </h1>
          
          <div className="max-w-2xl mx-auto flex gap-3 p-2 bg-slate-900 border border-white/10 rounded-2xl shadow-[0_20px_50px_rgba(0,0,0,0.5)]">
            <div className="pl-4 flex items-center text-slate-500"><Search size={22} /></div>
            <input 
              ref={inputRef}
              className="flex-1 bg-transparent border-none outline-none py-4 text-lg text-white"
              placeholder="Dán link Wikipedia tại đây..."
              onKeyDown={(e) => { if (e.key === 'Enter') handleFetch(); }}
            />
            <button 
              onClick={() => handleFetch()}
              disabled={loading}
              className="bg-blue-600 hover:bg-blue-500 px-10 py-4 rounded-xl font-black transition-all disabled:opacity-50 active:scale-95"
            >
              {loading ? <Loader2 className="animate-spin" /> : "TẠO"}
            </button>
          </div>

          <div className="mt-8 flex flex-wrap justify-center gap-2">
            {history.map((h, i) => (
              <button key={i} onClick={() => handleFetch(h)} className="px-4 py-2 bg-slate-800/80 hover:bg-slate-700 rounded-xl text-[11px] text-slate-500 hover:text-white transition-all">
                {h.split('/').pop()?.replace(/_/g, ' ')}
              </button>
            ))}
          </div>
        </header>

        <main>
          {loading && (
            <div className="py-32 text-center">
              <div className="w-10 h-10 border-4 border-blue-500/20 border-t-blue-500 rounded-full animate-spin mx-auto mb-4" />
              <p className="text-blue-500 font-bold tracking-widest text-xs uppercase animate-pulse">Đang bóc tách dữ liệu...</p>
            </div>
          )}
          
          {error && !loading && (
            <div className="max-w-md mx-auto p-6 bg-red-600/10 border border-red-500/20 text-red-400 rounded-2xl text-center mb-10">
              <AlertCircle size={20} className="mx-auto mb-2" />
              <p className="font-bold text-sm tracking-tight">{error}</p>
            </div>
          )}

          {events.length > 0 && !loading && (
            <div key={activeUrl} className="bg-slate-900/60 backdrop-blur-md p-6 md:p-12 rounded-[2.5rem] border border-white/10 shadow-2xl">
              <div className="flex flex-col md:flex-row justify-between items-center mb-12 gap-6">
                <h2 className="text-3xl font-black tracking-tight">Dòng thời gian ({events.length})</h2>
                <button 
                  onClick={() => window.open(activeUrl, '_blank')}
                  className="px-8 py-4 bg-white/5 hover:bg-white/10 border border-white/10 rounded-2xl font-black flex items-center gap-2 transition-all"
                >
                  XEM BÀI VIẾT GỐC <ExternalLink size={20} />
                </button>
              </div>

              <div className="h-[750px]">
                <Chrono
                  key={activeUrl}
                  items={events.map(e => ({ title: e.date, cardTitle: e.title, cardSubtitle: e.description }))}
                  mode="VERTICAL_ALTERNATING"
                  theme={{ 
                    primary: '#3b82f6', 
                    secondary: '#0f172a', 
                    cardBgColor: '#1e293b', 
                    cardForeColor: '#f8fafc', 
                    titleColor: '#3b82f6' 
                  }}
                  lineWidth={4}
                  enableOutline
                />
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
