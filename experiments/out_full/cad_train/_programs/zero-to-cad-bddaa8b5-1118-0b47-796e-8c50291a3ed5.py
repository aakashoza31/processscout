import sand3d as s3d
import math

MAX_DIM = 100.0
DRUM_OUTER_RADIUS = 45.0
DRUM_INNER_RADIUS = 30.0
DRUM_HEIGHT = 40.0
HUB_RADIUS = 12.0
HUB_THICKNESS = 10.0
FILLET_RADIUS = 0.5
CHAMFER_DIST = 1.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_CIRCLE_RADIUS = 20.0

# Closed inward cavity: 15 mm end plates and a 10 mm internal void.
drum = s3d.cylinder("Drum", 2 * DRUM_OUTER_RADIUS, DRUM_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", 2 * DRUM_INNER_RADIUS, DRUM_HEIGHT - 2 * (DRUM_OUTER_RADIUS - DRUM_INNER_RADIUS)), z=DRUM_OUTER_RADIUS - DRUM_INNER_RADIUS)
s3d.cut(drum, cavity)

hub = s3d.revolve("Hub", [(0, 0), (HUB_RADIUS, 0), (HUB_RADIUS, HUB_THICKNESS - CHAMFER_DIST), (HUB_RADIUS - CHAMFER_DIST, HUB_THICKNESS), (0, HUB_THICKNESS)])
hub = s3d.at(hub, z=DRUM_HEIGHT - HUB_THICKNESS / 2)
s3d.join(drum, hub)
s3d.hole(drum, BOLT_HOLE_DIAMETER, on=[s3d.Frame((BOLT_CIRCLE_RADIUS, 0, DRUM_HEIGHT + HUB_THICKNESS / 2))])
s3d.soften(drum, FILLET_RADIUS, angle=30)
