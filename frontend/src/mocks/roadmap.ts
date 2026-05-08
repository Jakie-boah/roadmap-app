
import type { RoadmapData } from "../types/roadmap.ts";







export const MOCK_DATA: RoadmapData = [
  {
    id: 1,
    icon: "🐍",
    title: "Python Core (Глубина)",
    items: [
      {
        id: 1,
        group: "Типизация & Runtime",
        text: "GIL — устройство, влияние на threading",
        badge: "must",
        is_checked: false,
      },
      {
        id: 2,
        group: "Типизация & Runtime",
        text: "CPython internals: байткод, dis модуль, __slots__",
        badge: "deep",
        is_checked: false,
      },
      {
        id: 3,
        group: "Типизация & Runtime",
        text: "Memory management: reference counting, cyclic GC",
        badge: "must",
        is_checked: false,
      },
      {
        id: 4,
        group: "Async & Concurrency",
        text: "asyncio event loop: задачи, future, cancellation",
        badge: "must",
        is_checked: false,
      },
      {
        id: 5,
        group: "Async & Concurrency",
        text: "TaskGroup (Python 3.11), structured concurrency",
        badge: "must",
        is_checked: false,
      },
    ],
  },
  {
    id: 2,
    icon: "🏗️",
    title: "Архитектура & Дизайн",
    items: [
      {
        id: 6,
        group: "Паттерны",
        text: "SOLID, DRY, KISS, YAGNI — с реальными примерами",
        badge: "must",
        is_checked: false,
      },
      {
        id: 7,
        group: "Паттерны",
        text: "Domain-Driven Design: Entity, ValueObject, Aggregate",
        badge: "must",
        is_checked: false,
      },
      {
        id: 8,
        group: "Микросервисы",
        text: "Circuit Breaker, Retry, Timeout, Bulkhead",
        badge: "must",
        is_checked: false,
      },
    ],
  },
];