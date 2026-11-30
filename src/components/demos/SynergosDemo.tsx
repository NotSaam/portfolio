import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import type { DemoProps } from "./types";
import { useAutoSteps } from "./useAutoSteps";
import { T_QUICK } from "../../lib/motion";

/**
 * Demo: SYNERG0S, equipo de 3 agentes de IA.
 * Flujo real de la app: llega una petición → el Orquestador la divide en
 * tareas con criterios → Develop entrega → Testing ejecuta las pruebas y
 * devuelve el fallo → Develop corrige → todo en verde → informe final.
 * Autoplay en bucle; fotograma final coherente (todo aprobado) si reduce.
 *
 * Contrato común:
 *  - export default, props DemoProps ({ playing })
 *  - useReducedMotion() + useAutoSteps(DURATIONS, { enabled: !reduce, playing })
 *  - rellena su contenedor y se ve bien a ~640×440 y reducido ~0.45 en tarjeta
 */

// Paso:        0 petición 1 plan  2 develop 3 falla 4 corrige 5 verde  6 informe
const DURATIONS = [1300, 1400, 1300, 1600, 1300, 1400, 3200] as const;

type AgentId = "orq" | "dev" | "test";

const AGENTS: { id: AgentId; name: string; color: string; says: readonly string[] }[] = [
  {
    id: "orq",
    name: "Orquestador",
    color: "#8b5cf6",
    says: [
      "En espera",
      "Divide la petición en 2 tareas con criterios",
      "Asigna la tarea 1 a Develop",
      "Pasa la entrega a Testing",
      "Devuelve la tarea 1 a Develop",
      "Tarea 1 cerrada. Asigna la tarea 2",
      "Informe final: 2 de 2 tareas aprobadas",
    ],
  },
  {
    id: "dev",
    name: "Develop",
    color: "#2dd4bf",
    says: [
      "En espera",
      "En espera",
      "Escribe contacto.html y sus estilos",
      "Entrega 1 enviada",
      "Marca el email como obligatorio",
      "Enlaza «Contacto» en el menú",
      "Ha terminado",
    ],
  },
  {
    id: "test",
    name: "Testing",
    color: "#38bdf8",
    says: [
      "En espera",
      "En espera",
      "En espera",
      "19 de 20 en verde: devuelve el fallo",
      "Espera la nueva entrega",
      "Tarea 1 aprobada: 20 de 20",
      "Ha terminado",
    ],
  },
];

/** Agente con el turno en cada paso. */
const ACTIVE: readonly (AgentId | null)[] = [null, "orq", "dev", "test", "dev", "test", "orq"];

type TaskState = "pendiente" | "en desarrollo" | "en pruebas" | "corrigiendo" | "aprobada";

const TASKS: { id: string; title: string; states: readonly (TaskState | null)[]; tests: readonly string[] }[] = [
  {
    id: "T1",
    title: "Crear la página de contacto y su formulario",
    states: [null, "pendiente", "en desarrollo", "en pruebas", "corrigiendo", "aprobada", "aprobada"],
    tests: ["", "", "", "19/20", "19/20", "20/20", "20/20"],
  },
  {
    id: "T2",
    title: "Actualizar la navegación en todas las páginas",
    states: [null, "pendiente", "pendiente", "pendiente", "pendiente", "en desarrollo", "aprobada"],
    tests: ["", "", "", "", "", "", "25/25"],
  },
];

const STATE_STYLE: Record<TaskState, string> = {
  pendiente: "border-line text-faint",
  "en desarrollo": "border-teal-neon/40 bg-teal-neon/10 text-teal-neon",
  "en pruebas": "border-blue-neon/40 bg-blue-neon/10 text-blue-neon",
  corrigiendo: "border-amber-300/40 bg-amber-300/10 text-amber-300",
  aprobada: "border-emerald-400/40 bg-emerald-400/10 text-emerald-400",
};

const LOG = [
  { at: 1, who: "orq", t: "Plan: 2 tareas con criterios de aceptación" },
  { at: 3, who: "test", t: "Falta form input[type=email][required]" },
  { at: 4, who: "dev", t: "Corregido en contacto.html. Entrega 2" },
  { at: 5, who: "test", t: "Tarea 1 aprobada a la segunda" },
  { at: 6, who: "orq", t: "Verificación final en verde" },
] as const;

const WHO_COLOR: Record<AgentId, string> = { orq: "#8b5cf6", dev: "#2dd4bf", test: "#38bdf8" };

export default function SynergosDemo({ playing = true }: DemoProps) {
  const reduce = useReducedMotion();
  const { step } = useAutoSteps(DURATIONS, { enabled: !reduce, playing });

  const done = step >= 6;
  const active = ACTIVE[step];
  const status = done ? "Completada" : step === 0 ? "Nueva petición" : "En marcha";

  return (
    <div className="flex h-full w-full items-center justify-center bg-[radial-gradient(ellipse_at_top,rgba(139,92,246,0.12),transparent_60%)] p-4 font-sans">
      <div className="relative flex h-full max-h-[440px] w-full max-w-[660px] flex-col overflow-hidden rounded-2xl border border-line bg-panel shadow-[0_30px_90px_-20px_rgba(0,0,0,0.85)]">
        {/* Barra superior */}
        <div className="flex shrink-0 items-center justify-between border-b border-line bg-panel-2/70 px-4 py-2.5">
          <div className="flex items-center gap-2.5">
            <span className="font-display text-sm font-bold tracking-[0.14em] text-ink">
              SYNERG<span className="font-mono text-teal-neon">0</span>S
            </span>
            <span className="font-mono text-[10px] text-faint">/ equipo de 3 agentes</span>
          </div>
          <span
            className={`rounded-full border px-2 py-0.5 font-mono text-[9px] tracking-wider uppercase transition-colors duration-300 ${
              done ? "border-emerald-400/40 bg-emerald-400/10 text-emerald-400" : "border-violet/40 bg-violet/10 text-violet"
            }`}
          >
            {status}
          </span>
        </div>

        <div className="grid min-h-0 flex-1 grid-cols-[1fr_1.1fr]">
          {/* ── Izquierda: petición y agentes ─────────────────────── */}
          <div className="flex min-h-0 flex-col gap-2 overflow-hidden border-r border-line p-3">
            <div className="rounded-md border border-line bg-night/70 px-2.5 py-2">
              <p className="hud-label">Petición del cliente</p>
              <p className="mt-1 text-[11px] leading-snug font-medium text-ink">
                «Añade una página de contacto a esta web»
                {step === 0 && !reduce && <span className="type-cursor" />}
              </p>
            </div>

            {AGENTS.map((a) => {
              const on = active === a.id;
              return (
                <motion.div
                  key={a.id}
                  initial={false}
                  animate={{ opacity: on || done ? 1 : 0.55 }}
                  transition={T_QUICK}
                  className="rounded-md border bg-night/50 px-2.5 py-2 transition-colors duration-300"
                  style={{ borderColor: on ? `${a.color}88` : "var(--color-line)" }}
                >
                  <div className="flex items-center justify-between">
                    <span className="flex items-center gap-1.5 text-[11px] font-semibold" style={{ color: a.color }}>
                      <span
                        className={`inline-block h-1.5 w-1.5 rounded-full ${on && !reduce ? "pulse-ring" : ""}`}
                        style={{ background: a.color }}
                      />
                      {a.name}
                    </span>
                    <span className="font-mono text-[8px] tracking-wider text-faint uppercase">
                      {on ? "su turno" : ""}
                    </span>
                  </div>
                  <p className="mt-1 truncate text-[10px] text-muted">{a.says[step]}</p>
                </motion.div>
              );
            })}
          </div>

          {/* ── Derecha: tablero y bitácora ───────────────────────── */}
          <div className="flex min-h-0 min-w-0 flex-col gap-2 overflow-hidden p-3">
            <p className="hud-label">Tablero de tareas</p>
            {TASKS.map((t) => {
              const state = t.states[step];
              const failing = t.id === "T1" && (step === 3 || step === 4);
              return (
                <motion.div
                  key={t.id}
                  initial={false}
                  animate={{ opacity: state ? 1 : 0.2, y: state || reduce ? 0 : 4 }}
                  transition={T_QUICK}
                  className="rounded-md border border-line bg-night/60 px-2.5 py-2"
                >
                  <div className="flex items-start justify-between gap-2">
                    <p className="text-[10.5px] leading-tight font-medium text-ink">
                      <span className="mr-1 font-mono text-[9px] text-faint">{t.id}</span>
                      {t.title}
                    </p>
                    {state && (
                      <span
                        className={`shrink-0 rounded-full border px-1.5 py-0.5 font-mono text-[8px] whitespace-nowrap transition-colors duration-300 ${STATE_STYLE[state]}`}
                      >
                        {state}
                      </span>
                    )}
                  </div>
                  <p className={`mt-1 font-mono text-[9px] tabular-nums ${failing ? "text-amber-300" : "text-muted"}`}>
                    {t.tests[step] ? `pruebas ${t.tests[step]}` : "pruebas —"}
                  </p>
                </motion.div>
              );
            })}

            <p className="hud-label mt-1">Bitácora</p>
            <div className="space-y-1">
              {LOG.map((l) => (
                <motion.p
                  key={l.t}
                  initial={false}
                  animate={{ opacity: step >= l.at ? 1 : 0, x: step >= l.at || reduce ? 0 : 8 }}
                  transition={T_QUICK}
                  className="truncate text-[9.5px] leading-tight text-muted"
                >
                  <span className="mr-1.5 font-mono text-[8px] uppercase" style={{ color: WHO_COLOR[l.who] }}>
                    {l.who}
                  </span>
                  {l.t}
                </motion.p>
              ))}
            </div>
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
              className="absolute right-3 bottom-3 rounded-xl border border-emerald-400/30 bg-night/95 px-3 py-2 shadow-xl backdrop-blur"
            >
              <p className="flex items-center gap-2 text-[11px] text-ink">
                <span className="pulse-ring inline-block h-1.5 w-1.5 rounded-full bg-emerald-400" />
                <span className="font-medium">2 de 2 tareas aprobadas</span>
                <span className="font-mono text-[9px] text-muted">45 pruebas en verde</span>
              </p>
            </motion.div>
          )}
        </AnimatePresence>
      </div>
    </div>
  );
}
