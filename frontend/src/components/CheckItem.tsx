import type {Item as CheckItemType} from "../types/roadmap.ts";

interface Props {
    item: CheckItemType;
    onToggle: (id: string) => void;
}


const BADGE_STYLES: Record<string, string> = {
    must: "badge-must",
    deep: "badge-deep",
    nice: "badge-nice",
};


const BADGE_LABELS: Record<string, string> = {
    "Must Know": "Must Know",
    "Deep Dive": "Deep Dive",
    "Nice to Have": "Nice to Have",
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