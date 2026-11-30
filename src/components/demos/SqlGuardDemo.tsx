import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import type { DemoProps } from "./types";
import { useAutoSteps } from "./useAutoSteps";
import { T_QUICK } from "../../lib/motion";

/**
 * Demo: mcp-sql-guard, servidor MCP de solo lectura con acceso por llamante.
 * Flujo real del servidor: el agente se identifica con su token → pide filas
 * y solo recibe las de su club → pide una columna oculta, una escritura y el
 * catálogo, y las tres se deniegan → cada llamada queda en la auditoría.
 * Autoplay en bucle; fotograma final coherente (todas las llamadas) si reduce.
 *
 * Contrato común:
 *  - export default, props DemoProps ({ playing })
 *  - useReducedMotion() + useAutoSteps(DURATIONS, { enabled: !reduce, playing })
 *  - rellena su contenedor y se ve bien a ~640×440 y reducido ~0.45 en tarjeta
 */

// Paso:        0 whoami 1 filas 2 columna 3 escritura 4 catálogo 5 final
const DURATIONS = [1300, 1500, 1500, 1400, 1400, 3200] as const;

const CALLS = [
  { at: 1, sql: "SELECT * FROM sessions", ok: true, why: "vista filtrada: solo las filas de su club" },
  { at: 2, sql: "SELECT salary_eur FROM players", ok: false, why: "columna oculta para su rol" },
  { at: 3, sql: "DELETE FROM players", ok: false, why: "la base se adjunta en solo lectura" },
  { at: 4, sql: "PRAGMA table_info(players)", ok: false, why: "el authorizer solo deja SELECT sobre las vistas" },
] as const;

const TABLES = [
  { name: "players", note: "su club · sin salary_eur" },
  { name: "sessions", note: "su club" },
  { name: "medical_notes", note: "jugadores de su club" },
] as const;

export default function SqlGuardDemo({ playing = true }: DemoProps) {
  const reduce = useReducedMotion();
  const { step } = useAutoSteps(DURATIONS, { enabled: !reduce, playing });

  const done = step >= 5;
  // whoami también cuenta como llamada auditada.
  const audited = Math.min(step + 1, CALLS.length + 1);

  return (
    <div className="flex h-full w-full items-center justify-center bg-[radial-gradient(ellipse_at_top,rgba(45,212,191,0.10),transparent_60%)] p-4 font-sans">
      <div className="relative flex h-full max-h-[440px] w-full max-w-[660px] flex-col overflow-hidden rounded-2xl border border-line bg-panel shadow-[0_30px_90px_-20px_rgba(0,0,0,0.85)]">
        {/* Barra superior */}
        <div className="flex shrink-0 items-center justify-between border-b border-line bg-panel-2/70 px-4 py-2.5">
          <div className="flex items-center gap-2.5">
            <span className="font-mono text-sm font-bold text-ink">
              mcp-sql-<span className="text-teal-neon">guard</span>
            </span>
            <span className="font-mono text-[10px] text-faint">/ solo lectura</span>
          </div>
          <span className="rounded-full border border-violet/40 bg-violet/10 px-2 py-0.5 font-mono text-[9px] tracking-wider text-violet">
            token: staff · club_id = 1
          </span>
        </div>

        <div className="scanlines grid min-h-0 flex-1 grid-cols-[0.8fr_1.2fr]">
          {/* ── Izquierda: lo que ve este llamante ─────────────────── */}
          <div className="flex min-h-0 flex-col gap-2 overflow-hidden border-r border-line p-3">
            <div className="rounded-md border border-line bg-night/70 px-2.5 py-2">
              <p className="hud-label">whoami</p>
              <p className="mt-1 font-mono text-[11px] text-ink">
                rol <span className="text-violet">staff</span>
                {step === 0 && !reduce && <span className="type-cursor" />}
              </p>
            </div>

            <p className="hud-label mt-1">Tablas visibles</p>
            {TABLES.map((t) => (
              <div key={t.name} className="rounded-md border border-line bg-night/50 px-2.5 py-1.5">
                <p className="font-mono text-[10.5px] text-ink">{t.name}</p>
                <p className="text-[9px] text-muted">{t.note}</p>
              </div>
            ))}

            <div className="mt-auto flex items-center justify-between rounded-md border border-line bg-night/60 px-2.5 py-1.5">
              <span className="font-mono text-[9.5px] text-violet">audit.jsonl</span>
              <motion.span
                key={audited}
                initial={reduce ? false : { opacity: 0, y: 4 }}
                animate={{ opacity: 1, y: 0 }}
                transition={T_QUICK}
                className="font-mono text-[9.5px] text-ink tabular-nums"
              >
                {audited} {audited === 1 ? "línea" : "líneas"}
              </motion.span>
            </div>
          </div>

          {/* ── Derecha: llamadas del agente ───────────────────────── */}
          <div className="flex min-h-0 min-w-0 flex-col gap-2 overflow-hidden p-3">
            <p className="hud-label">Llamadas del agente · query</p>
            {CALLS.map((c) => {
              const shown = step >= c.at;
              return (
                <motion.div
                  key={c.sql}
                  initial={false}
                  animate={{ opacity: shown ? 1 : 0, y: shown || reduce ? 0 : 6 }}
                  transition={T_QUICK}
                  className="rounded-md border border-line bg-night/60 px-2.5 py-2"
                >
                  <p className="truncate font-mono text-[10.5px] text-ink">{c.sql}</p>
                  <p className="mt-1.5 flex items-center gap-2">
                    <span
                      className={`shrink-0 rounded border px-1.5 py-0.5 font-mono text-[8px] tracking-wider ${
                        c.ok
                          ? "border-teal-neon/40 bg-teal-neon/10 text-teal-neon"
                          : "border-rose-400/40 bg-rose-400/10 text-rose-400"
                      }`}
                    >
                      {c.ok ? "ALLOW" : "DENY"}
                    </span>
                    <span className="truncate text-[9.5px] text-muted">{c.why}</span>
                  </p>
                </motion.div>
              );
            })}
          </div>
        </div>

        {/* Toast final */}
        <AnimatePresence>
          {done && (
            <motion.div
              initial={reduce ? false : { opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              exit={{ opacity: 0, y: 12 }}
              transition={T_QUICK}
              className="absolute right-3 bottom-3 rounded-xl border border-teal-neon/30 bg-night/95 px-3 py-2 shadow-xl backdrop-blur"
            >
              <p className="flex items-center gap-2 text-[11px] text-ink">
                <span className="pulse-ring inline-block h-1.5 w-1.5 rounded-full bg-teal-neon" />
                <span className="font-medium">1 permitida · 3 denegadas</span>
                <span className="font-mono text-[9px] text-muted">todo auditado</span>
              </p>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}
