import type { Section } from '../types/roadmap'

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
}