"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { person, ventures } from "@/content/site";

const base = process.env.NEXT_PUBLIC_BASE_PATH ?? "";

type Item = { href: string; label: string };

// in-page anchors and other sites stay as-is; site paths need the GitHub Pages base path (/adjop)
const withBase = (href: string) => (href.startsWith("/") ? `${base}${href}` : href);
const external = (href: string) => /^https?:/.test(href);

// «طباعة واستوديو»: one menu on every page that opens D.I.P (print) or the
// studio site. Opens on click or keyboard; closes on Escape or a click outside.
function Ventures() {
  const [open, setOpen] = useState(false);
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!open) return;
    const onDown = (e: PointerEvent) => !ref.current?.contains(e.target as Node) && setOpen(false);
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    document.addEventListener("pointerdown", onDown);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("pointerdown", onDown);
      document.removeEventListener("keydown", onKey);
    };
  }, [open]);
  return (
    <div ref={ref} className="relative">
      <button
        type="button"
        aria-expanded={open}
        aria-haspopup="true"
        onClick={() => setOpen((v) => !v)}
        className="flex items-center gap-2 rounded-full border border-gold/50 px-4 py-1.5 text-gold transition hover:bg-gold/10"
      >
        طباعة واستوديو
        <svg viewBox="0 0 12 12" className={`h-3 w-3 fill-current transition ${open ? "rotate-180" : ""}`} aria-hidden>
          <path d="M6 8.5 1.5 4h9z" />
        </svg>
      </button>
      {open && (
        <div className="absolute end-0 top-full mt-3 w-72 overflow-hidden rounded-2xl border border-line bg-night/95 p-2 shadow-2xl shadow-black/50 backdrop-blur-xl">
          {ventures.map((v) => (
            <a
              key={v.key}
              href={withBase(v.href)}
              target={external(v.href) ? "_blank" : undefined}
              rel={external(v.href) ? "noopener" : undefined}
              onClick={() => setOpen(false)}
              className="flex items-start gap-3 rounded-xl px-3 py-3 transition hover:bg-gold/10"
            >
              <span className="mt-0.5 rounded-full border border-gold/40 px-2.5 py-0.5 text-xs text-gold">{v.label}</span>
              <span className="grid">
                <b className="font-latin text-base text-cream" dir="ltr">{v.name}</b>
                <span className="text-xs leading-6 text-sand">{v.note}</span>
              </span>
            </a>
          ))}
        </div>
      )}
    </div>
  );
}

// Shared top bar. Each page passes its own in-page links and, optionally, one
// extra link (the work page links back to the story page). The
// «طباعة واستوديو» menu is on every page.
export default function Nav({ items, cta }: { items: Item[]; cta?: Item }) {
  const [scrolled, setScrolled] = useState(false);
  const [open, setOpen] = useState(false);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 40);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <header
      className={`fixed inset-x-0 top-0 z-50 transition-all duration-500 ${
        scrolled || open ? "border-b border-line/60 bg-ink/75 backdrop-blur-xl" : "border-b border-transparent"
      }`}
    >
      <div className="mx-auto flex h-16 max-w-[1240px] items-center justify-between gap-4 px-6">
        <Link href="/" className="flex items-center gap-3 font-display text-xl text-gold">
          <img src={`${base}/brand/logo.png`} alt="" width={36} height={34} className="h-9 w-auto" />
          {person.name}
        </Link>
        <nav className="hidden items-center gap-8 text-sm text-sand md:flex">
          {items.map((i) => (
            <a key={i.href} href={withBase(i.href)} className="relative transition hover:text-cream after:absolute after:-bottom-1 after:start-0 after:h-px after:w-0 after:bg-gold after:transition-all hover:after:w-full">
              {i.label}
            </a>
          ))}
          {cta && (
            <Link href={cta.href} className="relative transition hover:text-cream after:absolute after:-bottom-1 after:start-0 after:h-px after:w-0 after:bg-gold after:transition-all hover:after:w-full">
              {cta.label}
            </Link>
          )}
          <Ventures />
        </nav>
        <button
          type="button"
          className="grid h-10 w-10 place-items-center md:hidden"
          aria-label={open ? "اقفل القايمة" : "افتح القايمة"}
          aria-expanded={open}
          onClick={() => setOpen((v) => !v)}
        >
          <span className={`block h-px w-6 bg-cream transition ${open ? "translate-y-[3px] rotate-45" : "-translate-y-1"}`} />
          <span className={`block h-px w-6 bg-cream transition ${open ? "-translate-y-[3px] -rotate-45" : "translate-y-1"}`} />
        </button>
      </div>
      {open && (
        <nav className="flex max-h-[calc(100dvh-4rem)] flex-col gap-1 overflow-y-auto px-6 pb-6 md:hidden">
          {items.map((i) => (
            <a key={i.href} href={withBase(i.href)} onClick={() => setOpen(false)} className="border-b border-line/50 py-3 font-display text-2xl text-cream">
              {i.label}
            </a>
          ))}
          {cta && (
            <Link href={cta.href} onClick={() => setOpen(false)} className="border-b border-line/50 py-3 font-display text-2xl text-cream">
              {cta.label}
            </Link>
          )}
          <p className="mt-5 text-sm text-gold">طباعة واستوديو</p>
          <div className="mt-2 grid grid-cols-2 gap-2">
            {ventures.map((v) => (
              <a
                key={v.key}
                href={withBase(v.href)}
                target={external(v.href) ? "_blank" : undefined}
                rel={external(v.href) ? "noopener" : undefined}
                onClick={() => setOpen(false)}
                className="rounded-2xl border border-gold/40 p-4"
              >
                <span className="text-xs text-gold">{v.label}</span>
                <b className="mt-1 block font-latin text-lg text-cream" dir="ltr">{v.name}</b>
              </a>
            ))}
          </div>
        </nav>
      )}
    </header>
  );
}
