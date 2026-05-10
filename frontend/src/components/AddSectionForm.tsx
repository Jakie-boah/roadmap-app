import { useState } from 'react'

const PRESET_ICONS = ['🐍', '🏗️', '⚡', '🗄️', '🔐']

interface Props {
  orderIdx: number
  onAdd: (icon: string, title: string, orderIdx: number) => Promise<void>
}

type Step = 'idle' | 'title' | 'icon'

export function AddSectionForm({ orderIdx, onAdd }: Props) {
  const [step, setStep] = useState<Step>('idle')
  const [title, setTitle] = useState('')
  const [icon, setIcon] = useState('')
  const [customIcon, setCustomIcon] = useState('')
  const [loading, setLoading] = useState(false)

  const reset = () => {
    setStep('idle')
    setTitle('')
    setIcon('')
    setCustomIcon('')
  }

  const handleTitleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && title.trim()) setStep('icon')
    if (e.key === 'Escape') reset()
  }

  const handleSubmit = async (selectedIcon: string) => {
    const finalIcon = selectedIcon || customIcon
    if (!finalIcon || !title.trim()) return

    setLoading(true)
    try {
      await onAdd(finalIcon, title.trim(), orderIdx)
      reset()
    } finally {
      setLoading(false)
    }
  }

  const handleCustomIconKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && customIcon.trim()) handleSubmit(customIcon.trim())
    if (e.key === 'Escape') reset()
  }

  // idle — просто плюсик
  if (step === 'idle') {
    return (
      <button className="add-section-btn" onClick={() => setStep('title')}>
        <span className="add-section-plus">+</span>
        <span className="add-section-label">новая секция</span>
      </button>
    )
  }

  // step 1 — вводим title
  if (step === 'title') {
    return (
      <div className="add-section-form">
        <div className="add-section-field">
          <span className="add-section-hint">// название секции</span>
          <input
            autoFocus
            className="add-section-input"
            placeholder="Python Core..."
            value={title}
            onChange={e => setTitle(e.target.value)}
            onKeyDown={handleTitleKeyDown}
          />
          <span className="add-section-tip">Enter — далее · Esc — отмена</span>
        </div>
      </div>
    )
  }

  // step 2 — выбираем icon
  return (
    <div className="add-section-form">
      <div className="add-section-field">
        <span className="add-section-hint">// иконка для «{title}»</span>

        <div className="add-section-icons">
          {PRESET_ICONS.map(emoji => (
            <button
              key={emoji}
              className={`icon-option ${icon === emoji ? 'selected' : ''}`}
              onClick={() => {
                setIcon(emoji)
                handleSubmit(emoji)
              }}
              disabled={loading}
            >
              {emoji}
            </button>
          ))}
        </div>

        <div className="add-section-divider">// или своя</div>

        <input
          className="add-section-input"
          placeholder="🚀"
          value={customIcon}
          onChange={e => setCustomIcon(e.target.value)}
          onKeyDown={handleCustomIconKeyDown}
          maxLength={5}
          disabled={loading}
        />
        <span className="add-section-tip">Enter — сохранить · Esc — отмена</span>
      </div>
    </div>
  )
}