import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
RIM_WIDTH = 5.0
RIM_HEIGHT = 3.0
BOSS_FLAT_TO_FLAT = 20.0
BOSS_HEIGHT = 10.0
CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
CENTER_HOLE_DIAMETER = 5.0
HOLE_DEPTH = PLATE_THICKNESS + RIM_HEIGHT + BOSS_HEIGHT + RIB_HEIGHT
RIB_OVERLAP = PLATE_THICKNESS / 100

base = s3d.box("Base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
base = s3d.at(base, z=2.0)
rim = s3d.extrude("Rim", s3d.rect(PLATE_LENGTH - 2 * RIM_WIDTH, PLATE_WIDTH - 2 * RIM_WIDTH), RIM_HEIGHT)
rim = s3d.at(rim, z=PLATE_THICKNESS + 2.0)
boss = s3d.extrude("Boss", s3d.polygon(6, BOSS_FLAT_TO_FLAT), BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS + RIM_HEIGHT + 2.0, rz=30)
s3d.chamfer(boss, CHAMFER)
s3d.join(base, rim, boss)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
s3d.pocket(base, s3d.circle(CENTER_HOLE_DIAMETER), depth=5.0, on=base.face("top"))
rib_height_actual = RIB_HEIGHT + RIB_OVERLAP
rib_long = s3d.box("Long underside rib", RIB_WIDTH, PLATE_LENGTH - 2 * RIM_WIDTH, rib_height_actual)
rib_cross = s3d.box("Cross underside rib", PLATE_WIDTH - 2 * RIM_WIDTH, RIB_WIDTH, rib_height_actual)
s3d.join(base, rib_long, rib_cross)