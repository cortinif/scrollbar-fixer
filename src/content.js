/**
 * Scrollbar Fixer - content script
 * 
 * Automatically detects when multiple scrollable elements exist on a page
 * (for example, a body scrollbar + a scrollable div)
 * and slightly shifts inner scrollbars to the left by a few pixels.
 * 
 * This helps prevent overlapping scrollbars, which often makes one of them
 * difficult to interact with.
 * 
 * Author: Francesco Cortini
 * License: MIT
 */

function hasVerticalScrollbar(el) {
  const style = getComputedStyle(el);
  return (
    el.scrollHeight > el.clientHeight &&
    style.overflowY !== "hidden"
  );
}

function shiftScrollbars() {
  const allElements = Array.from(document.querySelectorAll("*"));
  const scrollables = allElements.filter(hasVerticalScrollbar);

  if (scrollables.length < 2) return;

  const offset = 8; // pixels - adjust as needed

  scrollables.forEach((el) => {
    if (el === document.body || el === document.documentElement) return;
    el.style.scrollbarGutter = "stable";
    el.style.marginRight = `${offset}px`;
  });
}

shiftScrollbars();
const observer = new MutationObserver(shiftScrollbars);
observer.observe(document.body, { childList: true, subtree: true });
window.addEventListener("resize", shiftScrollbars);
