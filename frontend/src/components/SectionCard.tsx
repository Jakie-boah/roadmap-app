import {useState} from "react"
import type {Section, Badge} from "../types/roadmap"
import {CheckItem} from "./CheckItem"
import {AddGroupForm} from "./AddGroupForm"
import {AddItemForm} from "./AddItemForm"  // ← добавь

interface Props {
    section: Section
    sectionIndex: number
    onToggle: (id: string) => void
    onAddGroup: (sectionId: string, title: string) => Promise<void>
    onAddItem: (groupId: string, text: string, badge: Badge) => Promise<void>

}

export function SectionCard({section, sectionIndex, onToggle, onAddGroup, onAddItem}: Props) {
    const [collapsed, setCollapsed] = useState(false)

    const checkedCount = section.groups.flatMap(g => g.items).filter(i => i.is_checked).length
    const totalCount = section.groups.flatMap(g => g.items).length

    return (
        <div className={`section s${sectionIndex} ${collapsed ? "collapsed" : ""}`}>
            <div
                className="section-header"
                onClick={() => setCollapsed(prev => !prev)}
            >
                <div className="section-icon">{section.icon}</div>
                <div className="section-title">{section.title}</div>
                <div className="section-progress">{checkedCount}/{totalCount}</div>
                <div className="section-toggle">▼</div>
            </div>

            <div className="section-body">
                {section.groups.map(group => (
                    <div key={group.id}>
                        <div className="subsection-title">{group.title}</div>

                        {group.items.map(item => (
                            <CheckItem
                                key={item.id}
                                item={item}
                                onToggle={onToggle}
                            />
                        ))}

                        <AddItemForm
                            groupId={group.id}
                            orderIdx={group.items.length + 1}
                            onAdd={(text: string, badge: Badge) => onAddItem(group.id, text, badge)}
                        />
                    </div>
                ))}
                {/* кнопка добавления группы — всегда видна */}
                <AddGroupForm
                    sectionId={section.id}
                    orderIdx={section.groups.length + 1}
                    onAdd={(title) => onAddGroup(section.id, title)}
                />
            </div>
        </div>
    )
}