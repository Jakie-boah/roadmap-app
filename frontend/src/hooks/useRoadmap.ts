import {useState} from 'react'
import type {RoadmapData, Badge} from '../types/roadmap'
import {MOCK_DATA} from '../mocks/roadmap'
import {api} from '../api/client'

export function useRoadmap() {
    const [sections, setSections] = useState<RoadmapData>(MOCK_DATA)

    const toggleItem = (itemId: string) => {
        setSections(prev =>
            prev.map(section => ({
                ...section,
                group: section.group.map(group => ({
                    ...group,
                    items: group.items.map(item =>
                        item.id === itemId
                            ? {...item, is_checked: !item.is_checked}
                            : item
                    ),
                })),
            }))
        )
    }

    const addSection = async (icon: string, title: string, orderIdx: number) => {
        const response = await api.createSection({icon, title, order_idx: orderIdx})

        setSections(prev => [
            ...prev,
            {
                id: response.id,
                icon,
                title,
                order_idx: orderIdx,
                group: [],
            }
        ])
    }

    const totalItems = sections
        .flatMap(s => s.group)
        .flatMap(g => g.items).length
    const checkedItems = sections
        .flatMap(s => s.group)
        .flatMap(g => g.items)
        .filter(i => i.is_checked).length


    const addGroup = async (sectionId: string, title: string) => {
        const orderIdx = (sections
            .find(s => s.id === sectionId)
            ?.group.length ?? 0) + 1

        const response = await api.createGroup({
            title,
            section_id: sectionId,
            order_idx: orderIdx,
        })

        setSections(prev => prev.map(section =>
            section.id === sectionId
                ? {
                    ...section,
                    group: [...section.group, {
                        id: response.id,
                        title,
                        section_id: sectionId,
                        order_idx: orderIdx,
                        items: [],
                    }]
                }
                : section
        ))
    }
    const addItem = async (groupId: string, text: string, badge: Badge) => {
        const sectionWithGroup = sections.find(s =>
            s.group.some(g => g.id === groupId)
        )
        const group = sectionWithGroup?.group.find(g => g.id === groupId)
        const orderIdx = (group?.items.length ?? 0) + 1

        const response = await api.createItem({
            group_id: groupId,
            text,
            badge,
            order_idx: orderIdx,
            is_checked: false,
        })

        setSections(prev => prev.map(section => ({
            ...section,
            group: section.group.map(g =>
                g.id === groupId
                    ? {
                        ...g,
                        items: [...g.items, {
                            id: response.id,
                            text,
                            badge,
                            group: g.title,
                            order_idx: orderIdx,
                            is_checked: false,
                        }]
                    }
                    : g
            )
        })))
    }

    return {sections, toggleItem, totalItems, checkedItems, addSection, addGroup, addItem}
}