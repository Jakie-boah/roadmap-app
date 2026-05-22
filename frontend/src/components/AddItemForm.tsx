import {useState} from 'react'
import type {Badge} from '../types/roadmap'

interface Props {
    groupId: string
    orderIdx: number
    onAdd: (text: string, badge: Badge) => Promise<void>
}

const BADGES: Badge[] = ['Must Know', 'Deep Dive', 'Nice to Have']

const BADGE_LABELS: Record<Badge, string> = {
    "Must Know": 'Must Know',
    "Deep Dive": 'Deep Dive',
    "Nice to Have": 'Nice to Have',
}

export function AddItemForm({onAdd}: Props) {
    const [active, setActive] = useState(false)
    const [text, setText] = useState('')
    const [badge, setBadge] = useState<Badge>('Must Know')
    const [loading, setLoading] = useState(false)

    const reset = () => {
        setActive(false)
        setText('')
        setBadge('Must Know')
    }

    const handleSubmit = async () => {
        if (!text.trim()) return
        setLoading(true)
        try {
            await onAdd(text.trim(), badge)
            reset()
        } finally {
            setLoading(false)
        }
    }

    const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
        if (e.key === 'Enter') handleSubmit()
        if (e.key === 'Escape') reset()
    }

    if (!active) {
        return (
            <button className="add-item-btn" onClick={() => setActive(true)}>
                <span className="add-section-plus">+</span>
                <span className="add-section-label">новый пункт</span>
            </button>
        )
    }


    return (
        <div className="add-item-form">
            <div className="add-item-row">
                <input
                    autoFocus
                    className="add-section-input add-item-input"
                    placeholder="Текст пункта..."
                    value={text}
                    onChange={e => setText(e.target.value)}
                    onKeyDown={handleKeyDown}
                    disabled={loading}
                />
                <select
                    className="add-item-select"
                    value={badge}
                    onChange={e => setBadge(e.target.value as Badge)}
                    disabled={loading}
                >
                    {BADGES.map(b => (
                        <option key={b} value={b}>{BADGE_LABELS[b]}</option>
                    ))}
                </select>
            </div>
            <span className="add-section-tip">Enter — сохранить · Esc — отмена</span>
        </div>
    )
}