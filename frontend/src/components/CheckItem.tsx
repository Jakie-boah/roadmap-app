import type {CheckItem as CheckItemType} from "../types/roadmap.ts";

interface Props {
    item: CheckItemType;
    onToggle: (id: number) => void;
}


const BADGE_STYLES: Record<string, string> = {
    must: "badge-must",
    deep: "badge-deep",
    nice: "badge-nice",
};


const BADGE_LABELS: Record<string, string> = {
    must: "must know",
    deep: "deep dive",
    nice: "nice to have",
};


export function CheckItem({item, onToggle}: Props) {
    return (
        <div
            className={`item ${item.is_checked ? "checked" : ""}`}
            onClick={() => onToggle(item.id)}
        >
            <div className="checkbox">
                {item.is_checked && <span className="checkmark">✓</span>}
            </div>

            <div className="item-text">{item.text}</div>

            <span className={`item-badge ${BADGE_STYLES[item.badge]}`}>
        {BADGE_LABELS[item.badge]}
      </span>
        </div>
    );
}