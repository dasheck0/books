# How 2D Worlds Take Shape

German edition · December 21, 2026 · [Read the book](../procedural-2d-terrain.pdf) · [Open the manuscript](procedural-2d-terrain.txt)

> [!CAUTION]
> **AI-generated for personal reading.** Errors, omissions and incorrect references are possible. Check primary sources and reproduce measurements before relying on or citing them. No warranty is given. To the fullest extent allowed by law, the author accepts no liability for use, reliance or citation. Mandatory liability remains unaffected. See the [reader notice](../../../../README.md) and [MIT License](../../../../LICENSE).

## Reading map

The courier, delivery rules, terrain parameters and maps are original teaching examples. The references explain the techniques. They do not report the outcomes for these seeds.

| Chapter and pages | Reference and use |
| --- | --- |
| 1 · 3–7 | Julian Togelius, Noor Shaker and Mark J. Nelson, [Introduction](https://www.pcgbook.com/chapter01.pdf) in *Procedural Content Generation in Games*. Scope of PCG, content generation during development and at runtime |
| 2 · 8–12 | MDN, [Math.imul](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/imul) and [unsigned right shift](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Unsigned_right_shift). JavaScript integer arithmetic in the coordinate sampler |
| 3 · 13–21 | Patricio Gonzalez Vivo and Jen Lowe, *The Book of Shaders*, [Noise](https://thebookofshaders.com/11/) and [Fractal Brownian Motion](https://thebookofshaders.com/13/). Interpolation, value and gradient noise, frequencies, amplitudes and octave sums |
| 4 · 22–27 | Amit Patel, [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) and [island shaping experiments](https://www.redblobgames.com/maps/terrain-from-noise/islands.html). Distance functions, sea levels and combining scales |
| 5 · 28–33 | Patel, [terrain from noise](https://www.redblobgames.com/maps/terrain-from-noise/) and [procedural elevation](https://www.redblobgames.com/x/1725-procedural-elevation/). Moisture as a second field and drainage as a design input |
| 6 · 34–39 | Patel, [Implementation of A*](https://www.redblobgames.com/pathfinding/a-star/implementation.html), sections on breadth-first search, path reconstruction and Dijkstra's algorithm. The lab uses four equal-cost directions and a queue |
| 7 · 40–45 | BorisTheBrave, [Classification of Tilesets](https://www.boristhebrave.com/2021/11/14/classification-of-tilesets/). Edge and corner encodings. The island uses its own four-bit convention and generated artwork |
| 8 · 46–53 | The [generator](procedural-2d-terrain.js) and [checks](procedural-2d-terrain-check.cjs) supply the measurements. The chunk examples illustrate a possible extension. The lab draws a finite map |
| 9 · 54–59 | Original side-view examples. The jump uses a discrete sequence of foot heights, not a Phaser physics trace. The lab covers the top-down world only |
| 60 | [Reading index](procedural-2d-terrain-navigation.json) with links to selected sections |
| 61–62 | Chapter sources, original examples and supporting code |
| 63 | Reader notice, exclusions of liability subject to mandatory law and full MIT License |

## Phaser 3.90.0

The lab targets this exact release. Other versions may differ.

- [Tilemap configuration](https://phaser.io/oss/docs/api-documentation/3.90.0/typedef/types-tilemaps) and [Tilemap](https://phaser.io/oss/docs/api-documentation/3.90.0/class/tilemaps-tilemap) for array data, `addTilesetImage` and `createLayer`
- [TextureManager](https://phaser.io/oss/docs/api-documentation/3.90.0/class/textures-texturemanager) for `addCanvas` and [TilemapLayer](https://phaser.io/oss/docs/api-documentation/3.90.0/class/tilemaps-tilemaplayer) for tile lookup and collision flags
- [BaseCamera](https://phaser.io/oss/docs/api-documentation/3.90.0/class/cameras-scene2d-basecamera) and [Arcade Physics Factory](https://phaser.io/oss/docs/api-documentation/3.90.0/class/physics-arcade-factory) for the optional moving-camera and collider discussion. These extensions were not exercised in the fixed-camera lab
- [Phaser source](https://cdn.jsdelivr.net/npm/phaser@3.90.0/dist/phaser.js) and [minified distribution](https://cdn.jsdelivr.net/npm/phaser@3.90.0/dist/phaser.min.js). Phaser is copyright 2024 Richard Davey, Phaser Studio Inc. Both HTML editions include its MIT notice alongside the repository license

## Reproducing the examples

Download the [offline lab](../procedural-2d-terrain-lab.html) and open it in a browser. The [readable HTML](procedural-2d-terrain-lab.html) instead loads the adjacent generator and the integrity-pinned Phaser distribution from jsDelivr. The offline edition inlines those two scripts in that order. The canvas tiles are drawn at startup.

Use Node.js 24 from the repository root to reproduce the measurements without Phaser or network access.

```sh
node game-development/how-2d-worlds-take-shape/de/materials/procedural-2d-terrain-check.cjs
```

The check uses seed 526, 72 columns, 48 rows, initial spacing 16, four octaves and two fixed points (17, 24) and (54, 24). Arrays are indexed by row first. The route has 39 steps at 0.46 and disappears at 0.47. Opening (31, 25) at 0.47 restores it. The bridge changes only the walkable grid. The underlying water count remains 2,408.

The separate batch includes each integer seed from 1 through 200 at both levels. The output codes B, S and C mean blocked endpoint, separated endpoints and connected endpoints. In each pair the first letter is the original low-water result. The second is the result after relocation (`moves`) or high water (`tides`). Relocation tests the nearest open cell within three Manhattan steps, with ties broken by row and then column. It does not impose a waterfront condition. These counts describe the selected cases only.

Figures 1–3 and 5–13 use samples, calculations or classifications from the generator. Figure 4 uses three illustrative support values. Figure 14 groups measured outcomes by category. Figure 15 shows the constructed jump. All illustrations were drawn specifically for this book.
