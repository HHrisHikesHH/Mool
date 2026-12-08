import { save, SIZES, useStore } from './store';
import { T } from './ui';
export function SizeControl() {
  const { size } = useStore();
  return (
    <div className="size-ctl">
      <span>{T.textSize}</span>
      <div>
        {SIZES.map((_, k) => (
          <button key={k} className={k === size ? 'on' : ''} style={{ fontSize: 13 + k * 3 }} onClick={() => save({ size: k })} aria-label={`${T.textSize} ${k + 1}`}>अ</button>
        ))}
      </div>
    </div>
  );
}
