# Agent Workshop

Una biblioteca pequeña de subagentes para **Claude Code**, pensada para gastar los tokens justos: cada agente tiene un trabajo concreto, el modelo más barato que lo hace bien, solo las herramientas que necesita y un prompt corto tipo contrato (qué recibe, qué devuelve, cuándo para).

Funciona por su cuenta: copias los agentes a tu Claude Code y listo. Si además usas [Agent Gauge](https://github.com/MartinMarch/claudecode-codex-widgetUsage), el widget los muestra con su mascota, por equipos y con cuánto gasta cada uno.

<p align="center"><img src="workshop.png" alt="Los agentes vistos en Agent Gauge: por equipos, con su mascota, modelo, herramienta y consumo" width="760"></p>

## Los agentes

| | Agente | Modelo | Equipo | Para qué |
|---|---|---|---|---|
| <img src="mascots/code-explorer.svg" width="48" alt=""> | `code-explorer` | Haiku | core | Encontrar dónde vive algo en el código y cómo fluye. Devuelve `archivo:línea`. No edita. |
| <img src="mascots/diff-reviewer.svg" width="48" alt=""> | `diff-reviewer` | Sonnet | core | Revisar un diff antes de hacer commit: bugs y riesgos, ordenados. No arregla. |
| <img src="mascots/implementer.svg" width="48" alt=""> | `implementer` | Sonnet + Codex | dev | Implementar una tarea concreta pasándole el tecleo a **Codex CLI** y comprobando el resultado. Gasta el uso de Codex en vez del de Claude. |
| <img src="mascots/sre-homelab.svg" width="48" alt=""> | `sre-homelab` | Sonnet | infra | Diagnosticar tu servidor por SSH (servicios, disco, contenedores). Solo lee y propone el arreglo; no toca nada. |
| <img src="mascots/designer.svg" width="48" alt=""> | `designer` | Opus | web-design | Diseñar y construir interfaces con una dirección visual clara, usando los tokens del proyecto. Lidera el equipo de diseño web. |
| <img src="mascots/web-builder.svg" width="48" alt=""> | `web-builder` | Sonnet + Codex | web-design | Levantar páginas a partir de un diseño ya decidido, pasándole el trabajo a Codex. |
| <img src="mascots/copywriter.svg" width="48" alt=""> | `copywriter` | Haiku | web-design | Escribir los textos de una web o interfaz: titulares, botones, formularios y errores. |
| <img src="mascots/web-auditor.svg" width="48" alt=""> | `web-auditor` | Haiku | web-design | Revisar accesibilidad, rendimiento y SEO antes de publicar. Solo lee. |

## Equipos

Un equipo es un grupo de agentes con un flujo de trabajo. Se define en `teams/<nombre>.md`: título, descripción, líder, miembros en orden y una insignia.

| | Equipo | Miembros | Flujo |
|---|---|---|---|
| <img src="mascots/team-web-design.svg" width="48" alt=""> | `web-design` · Diseño web | designer (líder), web-builder, copywriter, web-auditor | El diseñador fija el aspecto; la redactora y el constructor trabajan en paralelo; el auditor revisa; el diseñador da el visto bueno. Ver [`teams/web-design.md`](teams/web-design.md). |

Pídeselo a Claude así: *"Usa el equipo web-design para rehacer la landing"*.

Además, [`rules/pm.md`](rules/pm.md) son las reglas de **jefe de proyecto**: cuándo delegar y en quién. En Claude Code los subagentes no pueden lanzar a otros subagentes, así que el jefe es tu conversación principal y sus reglas van en tu `CLAUDE.md`.

## Instalar

Necesitas [Claude Code](https://docs.claude.com/en/docs/claude-code). Para `implementer`, además, [Codex CLI](https://github.com/openai/codex) (`npm install -g @openai/codex`).

**Windows** (PowerShell):

```powershell
git clone https://github.com/MartinMarch/Agent-Workshop.git
```

```powershell
cd Agent-Workshop; ./install.ps1
```

**macOS o Linux:**

```bash
git clone https://github.com/MartinMarch/Agent-Workshop.git && cd Agent-Workshop && ./install.sh
```

El instalador copia los agentes a `~/.claude/agents/` (disponibles en todos tus proyectos) y las mascotas a `~/.claude/agent-workshop/`. Abre Claude Code y escribe `/agents` para verlos.

Último paso, opcional pero recomendado: copia el contenido de [`rules/pm.md`](rules/pm.md) en tu `~/.claude/CLAUDE.md` para que Claude reparta el trabajo entre ellos.

**Solo para un proyecto:** `./install.ps1 -Project C:\ruta\al\proyecto` (o `./install.sh /ruta/al/proyecto`) los instala en `.claude/agents/` de ese proyecto.

## Actualizar y llevarlos a otra máquina

Los agentes viven en este repo; tu Claude Code tiene una copia.

- **Actualizar:** `git pull` y vuelve a ejecutar el instalador.
- **Otra máquina:** clona el repo allí y ejecuta el instalador. Ya está.
- **Tus cambios:** edita los `.md` en `agents/`, ejecuta el instalador y haz commit. Si editas directamente la copia de `~/.claude/agents/`, pásalos al repo antes de reinstalar o se sobrescribirán.

## Crear un agente

Copia uno parecido en `agents/` y cambia su cabecera:

```yaml
---
name: mi-agente            # sin espacios; es como Claude lo llama
description: ...           # cuándo usarlo. Es lo que más importa: Claude decide con esto
model: haiku               # haiku (barato) · sonnet · opus (caro, solo si hace falta)
tools: Read, Grep, Glob    # solo las que necesita
team: core                 # (Agent Workshop) para filtrar por equipos
mascot: mi-agente          # (Agent Workshop) mascots/mi-agente.svg
runs-on: codex             # (Agent Workshop, opcional) si delega en codex o copilot
---
```

`team`, `mascot` y `runs-on` son de este repo; Claude Code los ignora.

Para el cuerpo, la regla de oro: **un contrato, no un personaje**. Qué recibe, qué hace, qué devuelve exactamente y cuándo para. Nada de "eres un experto con 20 años de experiencia": cuesta tokens en cada llamada y no mejora el resultado.

**Mascota:** añade un mapa de 16×16 píxeles en [`tools/mascots.py`](tools/mascots.py) y ejecuta `python tools/mascots.py`.

## Licencia

MIT.
