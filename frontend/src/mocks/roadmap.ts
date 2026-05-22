import type {RoadmapData} from "../types/roadmap.ts";

export const MOCK_DATA: RoadmapData = [
    {
        id: "a1b2c3d4-0001-0001-0001-000000000001",
        icon: "🐍",
        title: "Python Core",
        order_idx: 1,
        group: [
            {
                id: "a1b2c3d4-0002-0001-0001-000000000001",
                title: "Типизация & Runtime",
                section_id: "a1b2c3d4-0001-0001-0001-000000000001",
                order_idx: 1,
                items: [
                    {
                        id: "a1b2c3d4-0003-0001-0001-000000000001",
                        text: "GIL — устройство, влияние на threading",
                        badge: "Must Know",
                        order_idx: 1,
                        group: "Типизация & Runtime",
                        is_checked: false,
                    },
                    {
                        id: "a1b2c3d4-0003-0001-0001-000000000002",
                        text: "Memory management: reference counting, cyclic GC",
                        badge: "Must Know",
                        order_idx: 1, group: "Типизация & Runtime",
                        is_checked: false,
                    },
                ]
            },
            {
                id: "a1b2c3d4-0002-0001-0001-000000000002",
                title: "Async & Concurrency",
                section_id: "a1b2c3d4-0001-0001-0001-000000000001",
                order_idx: 2,
                items: [
                    {
                        id: "a1b2c3d4-0003-0001-0002-000000000001",
                        text: "asyncio event loop: задачи, future, cancellation",
                        badge: "Must Know",
                        order_idx: 1, group: "Async & Concurrency",
                        is_checked: false,
                    },
                    {
                        id: "a1b2c3d4-0003-0001-0002-000000000002",
                        text: "TaskGroup (Python 3.11), structured concurrency",
                        badge: "Must Know",
                        order_idx: 1, group: "Async & Concurrency",
                        is_checked: false,
                    },
                ]
            }
        ]
    },
    {
        id: "a1b2c3d4-0001-0002-0001-000000000001",
        icon: "🏗️",
        title: "Архитектура & Дизайн",
        order_idx: 2,
        group: [
            {
                id: "a1b2c3d4-0002-0002-0001-000000000001",
                title: "Паттерны",
                section_id: "a1b2c3d4-0001-0002-0001-000000000001",
                order_idx: 1,
                items: [
                    {
                        id: "a1b2c3d4-0003-0002-0001-000000000001",
                        text: "SOLID, DRY, KISS, YAGNI — с реальными примерами",
                        badge: "Must Know",
                        order_idx: 1, group: "Паттерны",
                        is_checked: false,
                    },
                    {
                        id: "a1b2c3d4-0003-0002-0001-000000000002",
                        text: "Domain-Driven Design: Entity, ValueObject, Aggregate",
                        badge: "Must Know",
                        order_idx: 1, group: "Паттерны",
                        is_checked: false,
                    },
                ]
            },
            {
                id: "a1b2c3d4-0002-0002-0001-000000000002",
                title: "Микросервисы",
                section_id: "a1b2c3d4-0001-0002-0001-000000000001",
                order_idx: 2,
                items: [
                    {
                        id: "a1b2c3d4-0003-0002-0002-000000000001",
                        text: "Circuit Breaker, Retry, Timeout, Bulkhead",
                        badge: "Must Know",
                        order_idx: 1, group: "Микросервисы",
                        is_checked: false,
                    },
                    {
                        id: "a1b2c3d4-0003-0002-0002-000000000002",
                        text: "Service Mesh: Istio/Linkerd концепты",
                        badge: "Must Know",
                        order_idx: 1, group: "Микросервисы",
                        is_checked: false,
                    },
                ]
            }
        ]
    },
    {
        id: "a1b2c3d4-0001-0003-0001-000000000001",
        icon: "🗄️",
        title: "Базы данных",
        order_idx: 3,
        group: [
            {
                id: "a1b2c3d4-0002-0003-0001-000000000001",
                title: "PostgreSQL",
                section_id: "a1b2c3d4-0001-0003-0001-000000000001",
                order_idx: 1,
                items: [
                    {
                        id: "a1b2c3d4-0003-0003-0001-000000000001",
                        text: "MVCC, transaction isolation levels",
                        badge: "Must Know",
                        order_idx: 1, group: "PostgreSQL",
                        is_checked: false,
                    },
                    {
                        id: "a1b2c3d4-0003-0003-0001-000000000002",
                        text: "EXPLAIN ANALYZE — чтение планов запросов",
                        badge: "Must Know",
                        order_idx: 1, group: "PostgreSQL",
                        is_checked: false,
                    },
                ]
            },
            {
                id: "a1b2c3d4-0002-0003-0001-000000000002",
                title: "NoSQL",
                section_id: "a1b2c3d4-0001-0003-0001-000000000001",
                order_idx: 2,
                items: [
                    {
                        id: "a1b2c3d4-0003-0003-0002-000000000001",
                        text: "Redis: data structures, Lua scripts, SCAN vs KEYS",
                        badge: "Must Know",
                        order_idx: 1, group: "NoSQL",
                        is_checked: false,
                    },
                    {
                        id: "a1b2c3d4-0003-0003-0002-000000000002",
                        text: "Redis pub/sub vs Streams",
                        badge: "Must Know",
                        order_idx: 1, group: "NoSQL",
                        is_checked: false,
                    },
                ]
            }
        ]
    }
]