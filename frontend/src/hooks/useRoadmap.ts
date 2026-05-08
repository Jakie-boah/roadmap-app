import {useState} from "react";
import type {RoadmapData} from "../types/roadmap.ts";
import {MOCK_DATA} from "../mocks/roadmap.ts";


export function useRoadmap() {

    const [sections, setSections] = useState<RoadmapData>(MOCK_DATA);

    const toggleItem = (itemId: number) => {
        setSections((prev) =>
            prev.map((section) => ({
                ...section,
                items: section.items.map((item) =>
                    item.id === itemId
                        ? {...item, is_checked: !item.is_checked}
                        : item
                ),
            }))
        );
    };

    const totalItems = sections.flatMap((s) => s.items).length;
    const checkedItems = sections
        .flatMap((s) => s.items)
        .filter((i) => i.is_checked).length;

    return {sections, toggleItem, totalItems, checkedItems};
}
















