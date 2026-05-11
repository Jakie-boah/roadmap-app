import type {Section, Group, Item} from '../types/roadmap'

const BASE_URL = '/api'

async function request<T>(path: string, options?: RequestInit): Promise<T> {
    const response = await fetch(`${BASE_URL}${path}`, {
        headers: {'Content-Type': 'application/json'},
        ...options,
    })

    if (!response.ok) {
        const error = await response.json()
        throw error
    }

    return response.json()
}

export const api = {
    createSection: (data: { icon: string; title: string; order_idx: number }) =>
        request<Section>('/roadmap/section', {
            method: 'POST',
            body: JSON.stringify(data),
        }),

    createGroup: (data: { title: string; section_id: string; order_idx: number }) =>
        request<Group>('/roadmap/group', {
            method: 'POST',
            body: JSON.stringify(data)
        }),

    createItem: (data: { group_id: string; text: string; badge: string; order_idx: number; is_checked: boolean }) =>
        request<Item>('/roadmap/item', {
            method: 'POST',
            body: JSON.stringify(data)
        }),
}