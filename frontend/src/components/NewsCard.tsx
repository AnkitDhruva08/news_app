import { Calendar, User, ExternalLink } from "lucide-react";
import { NewsArticle } from "../utils/types";

const NewsCard = ({ article }: { article: NewsArticle }) => {
  return (
    <div className="bg-white rounded-2xl shadow-lg overflow-hidden transform hover:scale-[1.03] transition-transform duration-300 hover:shadow-2xl border border-gray-100">
      
      {/* Image Section */}
      {article.imageUrl && (
        <div className="relative h-56 overflow-hidden group">
          <img
            src={article.imageUrl}
            alt={article.title}
            className="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
          />
          <div className="absolute top-3 right-3">
            <span className="bg-gradient-to-r from-purple-500 to-pink-500 text-white px-3 py-1 rounded-full text-xs font-semibold shadow-md">
              {article.category || "General"}
            </span>
          </div>
          <a
            href={article.url}
            target="_blank"
            rel="noopener noreferrer"
            className="absolute inset-0 bg-black bg-opacity-25 opacity-0 group-hover:opacity-100 flex items-center justify-center text-white font-semibold text-sm transition-opacity duration-300"
          >
            <ExternalLink size={16} className="mr-2" /> Read More
          </a>
        </div>
      )}

      {/* Content Section */}
      <div className="p-6 flex flex-col justify-between h-full">
        {/* Title */}
        <h3 className="text-lg md:text-xl font-bold text-gray-800 mb-3 line-clamp-2 hover:text-purple-600 transition-colors">
          {article.title}
        </h3>

        {/* Description */}
        <p className="text-gray-600 mb-4 line-clamp-4 leading-relaxed">
          {article.description || article.content || "No description available."}
        </p>

        {/* Meta Info */}
        <div className="flex items-center justify-between text-sm text-gray-500 mt-auto">
          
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
