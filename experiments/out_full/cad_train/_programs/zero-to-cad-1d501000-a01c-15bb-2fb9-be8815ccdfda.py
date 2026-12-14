import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
PERIMETER_FILLET_RADIUS = 2.5
LIP_WIDTH = 10.0
LIP_HEIGHT = 3.0
CENTRAL_BOSS_DIAMETER = 30.0
CENTRAL_BOSS_HEIGHT = 12.0
CENTRAL_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 20.0
BOSS_TOP_FILLET = 1.0

base = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(base, PERIMETER_FILLET_RADIUS, edges="top")
outer_lip = s3d.extrude("lip", s3d.rect(PLATE_LENGTH - 2 * LIP_WIDTH, PLATE_WIDTH - 2 * LIP_WIDTH), LIP_HEIGHT)
inner_lip = s3d.extrude("lip opening", s3d.rect(PLATE_LENGTH - 4 * LIP_WIDTH, PLATE_WIDTH - 4 * LIP_WIDTH), LIP_HEIGHT)
s3d.cut(outer_lip, inner_lip)
s3d.at(outer_lip, z=PLATE_THICKNESS)
s3d.join(base, outer_lip)
boss = s3d.at(s3d.cylinder("boss", CENTRAL_BOSS_DIAMETER, CENTRAL_BOSS_HEIGHT), z=PLATE_THICKNESS + LIP_HEIGHT)
s3d.fillet(boss, BOSS_TOP_FILLET, edges="top")
s3d.join(base, boss)
s3d.hole(base, CENTRAL_HOLE_DIAMETER, on=(0, 0))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(4, 4, RIB_SPACING, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)