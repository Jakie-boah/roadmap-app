export type Badge = "must" | "deep" | "nice"


export interface CheckItem {
    id: string;
    text: string;
    badge: Badge;
    group: string;
    is_checked: boolean;
}


export interface Section {
    id: string;
    icon: string;
    title: string;
    order_idx: number;
    items: CheckItem[];
}


export type RoadmapData = Section[]