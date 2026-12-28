# Kit de Combate (MMA: UFC / PRIDE y WWE)

Módulo reutilizable en `kits/combat/` para crear Shorts 2.5D de curiosidades e historias de deportes de combate sin depender de clips con copyright.

## Módulos disponibles
- `from combat import arena3d`:
  - `arena3d.octagono(paleta="ufc", titulo_fondo="UFC", sub_fondo="MAIN EVENT", texto_fald="OCTAGON")`
  - `arena3d.ring(paleta="pride"|"wwe", titulo_fondo=..., sub_fondo=..., texto_fald=..., rampa=True)`
  - `arena3d.backstage(paleta="ufc"|"pride"|"wwe", titulo_fondo="WEIGH-IN", sub_fondo=..., bascula=True, mesa_prensa=False)`
- `from combat import hud2d`:
  - `hud2d.registrar_elenco()` registra: `mma_rojo`, `mma_azul`, `mma_champ`, `wwe_face`, `wwe_heel`, `ref_mma`, `ref_wwe`, `promotor`.
  - Overlays TV: `reloj_round(...)`, `placa_evento(...)`, `sello_combate(...)`, `tale_of_tape(...)`.
- `from combat import sfx`:
  - `sfx.campana()`, `sfx.golpe_ko()`, `sfx.arena(dur)`.

## Paletas integradas
- `ufc`: lona gris clara, acento rojo `#D92626` y azul `#2B6CE0`, arena oscura.
- `pride`: lona blanca, acento azul `#1E60D5` y dorado `#E6B830`.
- `wwe`: lona clara, cuerdas rojas `#D92626`, neón `#FF2E63` y rampa de entrada.
