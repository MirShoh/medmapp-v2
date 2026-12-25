import { useLayoutEffect, type RefObject } from "react";

/** Textarea that grows with its text up to `max` px (never more than 40% of the screen), then scrolls inside.
 *  `shown` re-measures a field that is mounted later (e.g. a chat window that opens). */
export function useAutosize(ref: RefObject<HTMLTextAreaElement | null>, value: string, max: number, shown: unknown = true) {
  useLayoutEffect(() => {
    const fit = () => {
      const el = ref.current;
      if (!el) return;
      const limit = Math.min(max, window.innerHeight * 0.4);
      el.style.height = "auto";
      const full = el.scrollHeight + el.offsetHeight - el.clientHeight; // text + borders
      el.style.height = `${Math.min(full, limit)}px`;
      el.style.overflowY = full > limit ? "auto" : "hidden";
    };
    fit();
    window.addEventListener("resize", fit);
    return () => window.removeEventListener("resize", fit);
  }, [ref, value, max, shown]);
}
