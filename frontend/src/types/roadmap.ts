export type Badge = "Must Know" | "Deep Dive" | "Nice to Have"


export interface Item {
    id: string;
    text: string;
    badge: Badge;
    group_id: string;
    order_idx: number;
    is_checked: boolean;
}


export interface Group {
    id: string;
    title: string;
    section_id: string;
    order_idx: number;
    items: Item[];
}


export interface Section {
    id: string;
    icon: string;
    title: string;
    order_idx: number;
    groups: Group[];
}


export type RoadmapData = Section[]
