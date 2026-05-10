export type Badge = "must" | "deep" | "nice"


export interface Item {
    id: string;
    text: string;
    badge: Badge;
    group: string;
    is_checked: boolean;
}


export interface Group {
    id: string;
    title: string;
    section_id: string;
    order_idx: number;
    items: Item[]

}


export interface Section {
    id: string;
    icon: string;
    title: string;
    order_idx: number;
    group: Group[];
}


export type RoadmapData = Section[]