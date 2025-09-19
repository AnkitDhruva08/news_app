const BASE_URL = "http://localhost:8000/api/news";

async function request<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const res = await fetch(`${BASE_URL}${endpoint}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });

  if (!res.ok) {
    const errorText = await res.text();
    throw new Error(errorText || "Request failed");
  }
  return res.json();
}

export const api = {
  getNews: () => request<{ articles: any[]; total_count: number }>("/"),
  createNews: (data: any) =>
    request("/create", { method: "POST", body: JSON.stringify(data) }),
  updateNews: (id: number, data: any) =>
    request(`/upadte/${id}`, { method: "PUT", body: JSON.stringify(data) }),
  deleteNews: (id: number) =>
    request(`/${id}`, { method: "DELETE" }),
};
