interface Props {
  total: number;
  checked: number;
}

export function ProgressBar({ total, checked }: Props) {
  const pct = total ? Math.round((checked / total) * 100) : 0;

  return (
    <div className="progress-wrapper">
      <span className="progress-label">// прогресс</span>
      <div className="progress-bar-outer">
        <div
          className="progress-bar-inner"
          style={{ width: `${pct}%` }}
        />
      </div>
      <span className="progress-count">
        {checked} / {total}
      </span>
    </div>
  );
}