import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
ISLAND_LENGTH = 40.0
ISLAND_WIDTH = 30.0
ISLAND_HEIGHT = 8.0
ISLAND_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 8.0
COUNTERSINK_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
EDGE_CHAMFER = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 15.0
HOLE_OFFSET = 5.0
BOSS_RADIUS = 10.0

base = s3d.at(s3d.extrude("base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(base, EDGE_CHAMFER, edges="top")
island = s3d.at(s3d.extrude("island", s3d.rect(ISLAND_LENGTH, ISLAND_WIDTH, r=ISLAND_FILLET_RADIUS), ISLAND_HEIGHT), z=RIB_HEIGHT)
s3d.join(base, island)

vertical_ribs = s3d.at(s3d.box("vertical rib", RIB_WIDTH, PLATE_WIDTH - 2 * RIB_SPACING, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(z=0))
horizontal_ribs = s3d.at(s3d.box("horizontal rib", PLATE_LENGTH - 2 * RIB_SPACING, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING).move(z=0))
s3d.join(base, vertical_ribs, horizontal_ribs)

boss_x = PLATE_LENGTH / 2 - MOUNT_HOLE_OFFSET
boss = s3d.at(s3d.cylinder("mounting boss", 2 * BOSS_RADIUS, PLATE_THICKNESS), x=boss_x, z=PLATE_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, MOUNT_HOLE_DIA, on=(boss_x, 0), depth=PLATE_THICKNESS)

hole_points = [
    (ISLAND_LENGTH / 2 - HOLE_OFFSET, ISLAND_WIDTH / 2 - HOLE_OFFSET),
    (-ISLAND_LENGTH / 2 + HOLE_OFFSET, ISLAND_WIDTH / 2 - HOLE_OFFSET),
    (-ISLAND_LENGTH / 2 + HOLE_OFFSET, -ISLAND_WIDTH / 2 + HOLE_OFFSET),
    (ISLAND_LENGTH / 2 - HOLE_OFFSET, -ISLAND_WIDTH / 2 + HOLE_OFFSET),
]
s3d.hole(base, HOLE_DIAMETER, on=hole_points, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))