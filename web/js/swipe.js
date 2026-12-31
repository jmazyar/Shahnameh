// swipe.js — turning pages with a finger or the arrow keys.
//
// A page marks its links to the previous and next page with data-turn="prev" and data-turn="next".
// Where text runs left to right, moving the finger left goes on, as in a book; from right to left, the other way.

const FAR = 50, FAST = 1200, EDGE = 24; // pixels, milliseconds, and the edge that phones use for "back"

/** Follows the link that lies in this direction ("left" or "right": where the finger goes). */
function turn(root, finger) {
  const link = root.querySelector("[data-turn]");
  if (!link) return false;
  const rightToLeft = getComputedStyle(link.parentElement).direction === "rtl";
  const target = root.querySelector(`[data-turn="${(finger === "left") !== rightToLeft ? "next" : "prev"}"]`);
  target?.click();
  return Boolean(target);
}

/** Whether something between the finger and the page can itself be moved sideways, such as an enlarged page. */
function movesSideways(element, root) {
  for (let e = element; e && e !== root; e = e.parentElement) if (e.scrollWidth > e.clientWidth + 1 && /auto|scroll/.test(getComputedStyle(e).overflowX)) return true;
  return false;
}

export function turnPagesIn(root) {
  let start;
  const end = (event) => {
    if (!start || event.touches.length) return;
    const [touch] = event.changedTouches;
    const [x, y] = [touch.clientX - start.x, touch.clientY - start.y];
    const quick = event.timeStamp - start.time < FAST;
    const selecting = !start.selected && !getSelection().isCollapsed; // the finger has marked words
    start = null;
    if (quick && !selecting && Math.abs(x) > FAR && Math.abs(x) > 1.5 * Math.abs(y)) turn(root, x < 0 ? "left" : "right");
  };
  root.addEventListener("touchstart", (event) => {
    const [touch] = event.touches;
    const fine = event.touches.length === 1 && touch.clientX > EDGE && touch.clientX < innerWidth - EDGE
      && (visualViewport?.scale ?? 1) < 1.05 && !event.target.closest("input, select, textarea") && !movesSideways(event.target, root);
    start = fine ? { x: touch.clientX, y: touch.clientY, time: event.timeStamp, selected: !getSelection().isCollapsed } : null;
    // The touched element itself listens for the end. When the page before is still being turned, the element
    // is gone from the page by then, and nothing around it hears of the finger any more.
    if (fine) event.target.addEventListener("touchend", end, { passive: true, once: true });
  }, { passive: true });
  addEventListener("keydown", (event) => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey || !/^Arrow(Left|Right)$/.test(event.key)) return;
    if (event.target.closest?.("input, select, textarea, dialog") || movesSideways(event.target, root)) return;
    if (turn(root, event.key === "ArrowRight" ? "left" : "right")) event.preventDefault();
  });
}
