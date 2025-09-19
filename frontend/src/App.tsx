import { useState } from "react";
import reactLogo from "./assets/react.svg";
const viteLogo = "/vite.svg";
import NewsPage from "./pages/NewsPage";
function App() {
  const [count, setCount] = useState(0);

  return (
    <NewsPage/>
  );
}

export default App;
