import { useEffect } from 'react';
import gsap from 'gsap';

// Opt in on a dedicated wrapper with data-motion-enter. Other content stays visible.
// The caller owns the persistent preference and supplies the current route identity.
export function usePageMotion(root, path, enabled, selector = '[data-motion-enter]') {
  useEffect(() => {
    const el = root.current;
    if (!enabled || !el || !selector || typeof window.matchMedia !== 'function') return;
    const preference = window.matchMedia('(prefers-reduced-motion: reduce)');
    let dispose;
    function apply() {
      dispose?.();
      dispose = undefined;
      if (preference.matches || !window.IntersectionObserver) return;
      const scope = gsap.context(() => {}, el);
      let active = true;
      const observer = new IntersectionObserver(entries => {
        if (!active) return;
        for (const {target, isIntersecting} of entries) {
          if (!isIntersecting || !el.contains(target)) continue;
          observer.unobserve(target);
          // Relative offset preserves the element's authored rest position.
          scope.add(() => {
            gsap.from(target, {y: '+=14', duration: 0.42, ease: 'power2.out'});
          });
        }
      });
      el.querySelectorAll(selector).forEach(node => observer.observe(node));
      dispose = () => {
        active = false;
        observer.disconnect();
        scope.revert();
      };
    }
    apply();
    preference.addEventListener('change', apply);
    return () => {
      preference.removeEventListener('change', apply);
      dispose?.();
    };
  }, [root, path, enabled, selector]);
}
