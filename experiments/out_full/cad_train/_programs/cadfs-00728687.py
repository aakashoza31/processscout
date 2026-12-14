import sand3d as s3d
import math

OUTER_RADIUS = 110
PLATE_THICKNESS = 25.4
ROUND_HOLE_CENTER_Y = 79.92
ROUND_HOLE_RADIUS = 23.87
HEPTAGON_APOTHEM = 35.95
HEPTAGON_SIDES = 7

plate = s3d.extrude("Plate", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
s3d.hole(plate, ROUND_HOLE_RADIUS * 2, on=(0, ROUND_HOLE_CENTER_Y))
heptagon = s3d.extrude("heptagon cutter", s3d.polygon(HEPTAGON_SIDES, 2 * HEPTAGON_APOTHEM / math.cos(math.pi / HEPTAGON_SIDES)), PLATE_THICKNESS * 2)
heptagon = s3d.at(heptagon, z=-PLATE_THICKNESS / 2, rz=180 / HEPTAGON_SIDES)
s3d.cut(plate, heptagon)
