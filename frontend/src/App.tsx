import { useRoadmap } from "./hooks/useRoadmap";
import { ProgressBar } from "./components/ProgressBar";
import { SectionCard } from "./components/SectionCard";

export default function App() {
  const { sections, toggleItem, totalItems, checkedItems } = useRoadmap();

  return (
    <div className="container">
      <header>
        <div className="header-tag">// knowledge sync</div>
        <h1>Senior Python<br />Backend Roadmap</h1>
        <div className="subtitle">
          Отмечай то, что знаешь — и видь, где растёшь
        </div>
      </header>

      <ProgressBar total={totalItems} checked={checkedItems} />

      <div className="sections">
        {sections.map((section, index) => (
          <SectionCard
            key={section.id}
            section={section}
            sectionIndex={index}
            onToggle={toggleItem}
          />
        ))}
      </div>
    </div>
  );
}