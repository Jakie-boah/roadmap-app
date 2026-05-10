import { useState } from 'react'
import type { RoadmapData } from '../types/roadmap'
import { MOCK_DATA } from '../mocks/roadmap'
import { api } from '../api/client'

export function useRoadmap() {
  const [sections, setSections] = useState<RoadmapData>(MOCK_DATA)

  const toggleItem = (itemId: number) => {
    setSections(prev =>
      prev.map(section => ({
        ...section,
        items: section.items.map(item =>
          item.id === itemId
            ? { ...item, is_checked: !item.is_checked }
            : item
        ),
      }))
    )
  }

  const addSection = async (icon: string, title: string, orderIdx: number) => {
    const created = await api.createSection({ icon, title, order_idx: orderIdx })

    // добавляем в локальный стейт — не перезапрашиваем весь список
    setSections(prev => [
      ...prev,
      { ...created, items: [] }
    ])
  }

  const totalItems = sections.flatMap(s => s.items).length
  const checkedItems = sections.flatMap(s => s.items).filter(i => i.is_checked).length

  return { sections, toggleItem, totalItems, checkedItems, addSection }
}