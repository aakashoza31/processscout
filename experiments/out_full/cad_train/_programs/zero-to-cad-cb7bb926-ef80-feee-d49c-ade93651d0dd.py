import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
BOSS_RADIUS = 20.0
BOSS_HEIGHT = 12.0
FILLET_RADIUS = 2.0
MOUNTING_HOLE_DIAMETER = 6.0
MOUNTING_HOLE_OFFSET = 10.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 2.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 8.0
RIB_DEPTH = 4.0
RIB_MARGIN = 5.0
RIB_SPACING = 20.0

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
s3d.at(plate, z=1)
ribs = s3d.at(s3d.box("XRib", RIB_WIDTH, PLATE_WIDTH - 2 * RIB_MARGIN, RIB_DEPTH), on=s3d.grid(4, 1, RIB_SPACING).move(x=-RIB_SPACING / 4), z=0)
ribs_y = s3d.at(s3d.box("YRib", PLATE_LENGTH - 2 * RIB_MARGIN, RIB_WIDTH, RIB_DEPTH), on=s3d.grid(4, 1, RIB_SPACING).turn(rz=90).move(y=-RIB_SPACING / 4), z=0)
s3d.join(plate, ribs, ribs_y)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
boss = s3d.at(boss, z=PLATE_THICKNESS - PLATE_THICKNESS / 3)
s3d.join(plate, boss)
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNTING_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNTING_HOLE_OFFSET))
s3d.pocket(plate, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=s3d.Frame((0, 0, PLATE_THICKNESS + 1)) )