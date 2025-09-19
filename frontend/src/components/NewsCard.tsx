import { Calendar, User } from "lucide-react";
import { NewsArticle } from "../utils/types";

// NewsCard Component (Read-Only)
const NewsCard = ({ article }: { article: NewsArticle }) => {
  const fallbackImage =
    "https://images.unsplash.com/photo-1504711434969-e33886168f5c?w=800&h=400&fit=crop";

  return (
    <div className="bg-white rounded-2xl shadow-md overflow-hidden transform hover:scale-[1.02] transition-all duration-300 hover:shadow-2xl border border-gray-100">
      
      {/* Image Section */}
      <div className="relative h-52 overflow-hidden">
        <img
          src={article.imageUrl || fallbackImage}
          alt={article.title}
          className="w-full h-full object-cover"
        />
        <div className="absolute top-3 right-3">
          <span className="bg-gradient-to-r from-purple-500 to-pink-500 text-white px-3 py-1 rounded-full text-xs font-medium shadow-md">
            {article.category || "General"}
          </span>
        </div>
      </div>

      {/* Content Section */}
      <div className="p-6">
        {/* Title */}
        <h3 className="text-xl font-bold text-gray-800 mb-3 line-clamp-2 hover:text-purple-600 transition-colors">
          {article.title}
        </h3>

        {/* Description / Content */}
        <p className="text-gray-600 mb-4 line-clamp-3 leading-relaxed">
          {article.description || article.content || "No description available."}
        </p>

        {/* Meta Info */}
        <div className="flex items-center justify-between text-sm text-gray-500">
          <div className="flex items-center gap-2">
            <User size={16} />
            <span className="font-medium">{article.author || "Unknown"}</span>
          </div>
          <div className="flex items-center gap-2">
            <Calendar size={16} />
            <span>
              {article.publishedAt
                ? new Date(article.publishedAt).toLocaleDateString()
                : "N/A"}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

export default NewsCard;
