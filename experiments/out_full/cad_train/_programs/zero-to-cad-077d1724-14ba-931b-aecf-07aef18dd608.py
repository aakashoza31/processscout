import sand3d as s3d

OUTER_RADIUS = 45.0
PLATE_THICKNESS = 12.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.0
HOLE_CIRCLE_RADIUS = 28.0
HOLE_COUNT = 5
SLOT_WIDTH = 6.0
SLOT_ANGLE = 0.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0

PLATE_DEPTH = PLATE_THICKNESS - BOSS_HEIGHT
RIB_CENTER_RADIUS = BOSS_RADIUS + RIB_THICKNESS / 2

plate = s3d.extrude("plate", s3d.circle(OUTER_RADIUS * 2), PLATE_DEPTH)
plate = s3d.at(plate, z=BOSS_HEIGHT)
opening = s3d.extrude("opening", s3d.circle(BOSS_RADIUS * 2), PLATE_DEPTH + 2)
opening = s3d.at(opening, z=BOSS_HEIGHT - 1)
s3d.cut(plate, opening)
s3d.fillet(plate, FILLET_RADIUS)

rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS)
ribs = s3d.at(rib, x=RIB_CENTER_RADIUS, z=0)
ribs = s3d.at(ribs, on=s3d.ring(HOLE_COUNT, RIB_CENTER_RADIUS))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS), depth=PLATE_THICKNESS)