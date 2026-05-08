export type Badge = "must" | "deep" | "nice"


export interface CheckItem {
    id: number;
    text: string;
    badge: Badge;
    group: string;
    is_checked: boolean;
}


export interface Section {
    id: number;
    icon: string;
    title: string;
    items: CheckItem[];
}


export type RoadmapData = Section[]