import {useState} from 'react'

interface Props {
    sectionId: string
    orderIdx: number
    onAdd: (title: string) => Promise<void>
}

export function AddGroupForm({onAdd}: Props) {
    const [active, setActive] = useState(false)
    const [title, setTitle] = useState('')
    const [loading, setLoading] = useState(false)

    const reset = () => {
        setActive(false)
        setTitle('')
    }

    const handleKeyDown = async (e: React.KeyboardEvent<HTMLInputElement>) => {
        if (e.key === 'Enter' && title.trim()) {
            setLoading(true)
            try {
                await onAdd(title.trim())
                reset()
            } finally {
                setLoading(false)
            }
        }
        if (e.key === 'Escape') reset()
    }

    if (!active) {
        return (
            <button className="add-group-btn" onClick={() => setActive(true)}>
                <span className="add-section-plus">+</span>
                <span className="add-section-label">новая группа</span>
            </button>
        )
    }

    return (
        <div className="add-group-form">
            <span className="add-section-hint">// название группы</span>
            <input
                autoFocus
                className="add-section-input"
                placeholder="Типизация & Runtime..."
                value={title}
                onChange={e => setTitle(e.target.value)}
                onKeyDown={handleKeyDown}
                disabled={loading}
            />
            <span className="add-section-tip">Enter — сохранить · Esc — отмена</span>
        </div>
    )
}