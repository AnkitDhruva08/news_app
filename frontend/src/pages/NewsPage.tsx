import { useEffect, useState } from "react";
import { AlertCircle, Hash, Clock, TrendingUp } from "lucide-react";
import NewsCard from "../components/NewsCard";
import { NewsArticle } from "../utils/types";
import Loader from "../components/Loader";
import StatsCard from "../components/StatsCard";

// Main NewsPage Component
const NewsPage = () => {
  const [articles, setArticles] = useState<NewsArticle[]>([]);
  const [loading, setLoading] = useState(true);
  const [totalTimeTaken, setTotalTimeTaken] = useState<number | null>(null);
  const [error, setError] = useState<string | null>(null);

  const API_BASE_URL = "http://localhost:8000/api";

  // Fetch news from backend
  const fetchNews = async () => {
    try {
      setLoading(true);
      setError(null);

      const response = await fetch(`${API_BASE_URL}/news`);
      if (!response.ok)
        throw new Error(`HTTP error! status: ${response.status}`);

      const data = await response.json();
      console.log('data ==<<<>>', data)
      setArticles(data.articles || []);
      setTotalTimeTaken(data.total_time_taken ?? null);
    } catch (err) {
      console.error("Error fetching news:", err);
      setError("Failed to fetch articles. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchNews(); 
  
    const interval = setInterval(() => {
      fetchNews();
    }, 60000);
  
    return () => clearInterval(interval); 
  }, []);
  

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-50 via-pink-50 to-blue-50">
      <div className="max-w-7xl mx-auto px-6 py-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold bg-gradient-to-r from-purple-600 to-pink-600 bg-clip-text text-transparent mb-2">
            📰 News
          </h1>
          <p className="text-gray-600">Latest news fetched from the backend</p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <StatsCard
            title="Total Articles"
            value={articles.length}
            icon={Hash}
            color="border-blue-500"
          />
          <StatsCard
            title="Response Time"
            value={totalTimeTaken ? `${totalTimeTaken} ms` : "N/A"}
            icon={Clock}
            color="border-green-500"
          />
          <StatsCard
            title="Active Sources"
            value={
              new Set(articles.map((a) => a.sourceName).filter(Boolean)).size
            }
            icon={TrendingUp}
            color="border-purple-500"
          />
        </div>

        {/* Error Message */}
        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg flex items-center gap-3">
            <AlertCircle className="text-red-500" size={20} />
            <span className="text-red-700">{error}</span>
            <button
              onClick={() => setError(null)}
              className="ml-auto text-red-500 hover:text-red-700"
            >
              ✕
            </button>
          </div>
        )}

        {/* Loader or Empty State */}
        {loading ? (
          <Loader />
        ) : !articles.length ? (
          <div className="text-center py-20">
            <div className="text-6xl mb-4">📰</div>
            <h3 className="text-2xl font-bold text-gray-800 mb-2">
              No Articles Yet
            </h3>
            <p className="text-gray-600">
              No news articles available at the moment.
            </p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-8">
            {articles.map((article, index) => (
              <NewsCard key={article.id || index} article={article} />
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default NewsPage;
