import sand3d as s3d

OUTER_DIAMETER = 50.0
INNER_DIAMETER = 20.0
PLATE_THICKNESS = 5.0
GROOVE_WIDTH = 1.5
GROOVE_DEPTH = 2.0
INNER_FILLET_RADIUS = 0.3
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_OFFSET = INNER_DIAMETER / 2 + 5.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = 1.0
RIB_COUNT = 6
BOSS_EXTRA_RADIUS = 2.0
BOSS_HEIGHT = 1.0

base = s3d.extrude("Washer", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
s3d.fillet(base, INNER_FILLET_RADIUS, edges="all")
# Recess the top inside the outer rim, leaving the 2 mm high peripheral land.
s3d.pocket(base, s3d.circle(OUTER_DIAMETER - 2 * GROOVE_DEPTH), depth=GROOVE_WIDTH, on=base.face("top"))
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.ring(4, MOUNT_HOLE_OFFSET, angle=360))

boss = s3d.extrude("Boss", s3d.circle(INNER_DIAMETER + 2 * BOSS_EXTRA_RADIUS), BOSS_HEIGHT)
s3d.hole(boss, INNER_DIAMETER)
s3d.at(boss, z=PLATE_THICKNESS - BOSS_HEIGHT)
s3d.join(base, boss)

rib = s3d.box("Radial rib", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, INNER_DIAMETER / 2), z=0)
s3d.join(base, ribs)