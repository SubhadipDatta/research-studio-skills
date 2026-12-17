# Animation production guide

## 2D, scientific diagrams and typography

Separate artwork into named vector or raster layers. Choose anchors, parent relationships, path direction and draw order. Block poses at important points, then add timing, holds and anticipation. Keep anatomy, joint limits and contact points consistent for articulated subjects. Use rigging or redraws when viewpoint changes. Preserve text and vector masters. Check thin strokes and small type at delivery size.

For quantitative graphics lock scales, legend and units across frames. Animate the reveal of observations without shifting the baseline. Preserve missing observations as gaps. Avoid smoothing an apparent trend into a stronger claim. For maps preserve extent, scale, source, observation dates and the distinction between areas with no observations and zero values. For a lower third, test against both bright and dark shots and reserve a separate caption zone.

## 3D and compositing

Set scene units, axes, origin, world scale and frame rate. Derive geometry from documented parameters. Check mesh normals, dimensions, topology and material scale. Set the camera lens and reference markers before lighting. Use real geometry for parallax, collision and lighting. When animating bodies, check weight transfer, foot sliding and contact shadows. For field or flow simulations validate time step, mass or energy behavior and sensitivity to resolution. Label stylized particles and illustrative colors explicitly.

Use a storyboard playblast to check camera continuity and silhouette. Keep scene files, textures, cache manifest and random seeds. Use low-sample test frames, then render restartable frame sequences. For compositing match reference lens, lighting direction, grain, frame rate, color space and alpha interpretation. Keep linear compositing and display transforms distinct. Inspect edge halos on light and dark backgrounds. Archive a clean plate and a version with readable annotations.

## Local preview recipes

Use Python with Pillow, NumPy and imageio-ffmpeg. Run these commands from the installed skill folder, writing into a new project output path.

```sh
python scripts/render.py assets/scene.json --mode chart --output chart.mp4
python scripts/render.py assets/scene.json --mode surface --output surface.mp4
```

Use the demo only for testing. Replace its visible synthetic label with accurate provenance when supplying real data. Chart samples must be equally spaced. Use null for gaps. The surface uses a rectangular grid with regular spacing, row and column indices, orthographic projection and a rotating camera. Height is normalized for display and must not be interpreted as a physical vertical scale. Normalize the horizontal grid to equal cell dimensions before use. Neither mode infers unseen measurements. For precise geographic maps use a georeferenced renderer.

Keep title, measurement units and source label short. The helper refuses labels too wide for its fixed frame. Both modes export silent 1280×720 previews at 25 fps. Use the JSON and script as editable source. Inspect the companion static preview and the rendered video, then pass them to an editor for captions or voice-over.
