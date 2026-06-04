import {useState, useEffect} from 'react'
import type {RoadmapData, Badge} from '../types/roadmap'
import {api} from '../api/client'

export function useRoadmap() {
    const [sections, setSections] = useState<RoadmapData>([])
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        api.getRoadmap()
            .then(setSections)
            .finally(() => setLoading(false))
    }, [])

    const toggleItem = (itemId: string) => {
        setSections(prev =>
            prev.map(section => ({
                ...section,
                groups: section.groups.map(group => ({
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
                groups: [],
            }
        ])
    }

    const totalItems = sections
        .flatMap(s => s.groups)
        .flatMap(g => g.items).length
    const checkedItems = sections
        .flatMap(s => s.groups)
        .flatMap(g => g.items)
        .filter(i => i.is_checked).length

    const addGroup = async (sectionId: string, title: string) => {
        const orderIdx = (sections
            .find(s => s.id === sectionId)
            ?.groups.length ?? 0) + 1

        const response = await api.createGroup({
            title,
            section_id: sectionId,
            order_idx: orderIdx,
        })

        setSections(prev => prev.map(section =>
            section.id === sectionId
                ? {
                    ...section,
                    groups: [...section.groups, {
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
            s.groups.some(g => g.id === groupId)
        )
        const group = sectionWithGroup?.groups.find(g => g.id === groupId)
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
            groups: section.groups.map(g =>
                g.id === groupId
                    ? {
                        ...g,
                        items: [...g.items, {
                            id: response.id,
                            text,
                            badge,
                            group_id: groupId,
                            order_idx: orderIdx,
                            is_checked: false,
                        }]
                    }
                    : g
            )
        })))
    }

    return {sections, loading, toggleItem, totalItems, checkedItems, addSection, addGroup, addItem}
}
