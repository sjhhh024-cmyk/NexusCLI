import "./App.css";
import { ping } from "./ipc";

function App() {
  void ping();
  return (
    <div className="app">
      <aside className="sidebar">Workspaces</aside>
      <main className="center">
        <div className="tabs">Tabs</div>
        <div className="editor">Editor</div>
        <div className="terminal">Terminal</div>
      </main>
      <aside className="right">Chat</aside>
    </div>
  );
}

export default App;
