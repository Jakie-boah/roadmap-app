import {useState} from "react";
import type {Section} from "../types/roadmap";
import {CheckItem} from "./CheckItem";


interface Props {
    section: Section;
    sectionIndex: number;
    onToggle: (id: number) => void;
}


export function SectionCard({section, sectionIndex, onToggle}: Props) {
    // локальный стейт — только этот компонент знает открыт он или нет
    // в useRoadmap это не нужно — это чисто UI состояние
    const [collapsed, setCollapsed] = useState(false);

    const checkedCount = section.items.filter((i) => i.is_checked).length;
    const totalCount = section.items.length;

    // группируем айтемы по полю group
    // аналог itertools.groupby в Python
    const groups = section.items.reduce<Record<string, typeof section.items>>(
        (acc, item) => {
            if (!acc[item.group]) acc[item.group] = [];
            acc[item.group].push(item);
            return acc;
        },
        {}
    );

    return (
        <div className={`section s${sectionIndex} ${collapsed ? "collapsed" : ""}`}>
            {/* section header — кликабельный */}
            <div
                className="section-header"
                onClick={() => setCollapsed((prev) => !prev)}
            >
                <div className="section-icon">{section.icon}</div>
                <div className="section-title">{section.title}</div>
                <div className="section-progress">
                    {checkedCount}/{totalCount}
                </div>
                <div className="section-toggle">▼</div>
            </div>

            {/* section body — список айтемов по группам */}
            <div className="section-body">
                {Object.entries(groups).map(([groupName, items]) => (
                    <div key={groupName}>
                        <div className="subsection-title">{groupName}</div>
                        {items.map((item) => (
                            <CheckItem
                                key={item.id}
                                item={item}
                                onToggle={onToggle}
                            />
                        ))}
                    </div>
                ))}
            </div>
        </div>
    );
}