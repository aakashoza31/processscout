import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
BOSS_DIAMETER = 40.0
BOSS_DEPTH = 2.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
MOUNT_HOLE_DIA = 8.0
MOUNT_HOLE_OFFSET = 15.0
CHAMFER_DISTANCE = 0.5
HOLE_COUNT = 4

base = s3d.cylinder("base", OUTER_DIAMETER, PLATE_THICKNESS)
rib_outer = s3d.at(s3d.cylinder("rib outer", OUTER_DIAMETER, RIB_HEIGHT), z=PLATE_THICKNESS)
rib_inner = s3d.at(s3d.cylinder("rib inner", OUTER_DIAMETER - 2 * RIB_WIDTH, RIB_HEIGHT + PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.cut(rib_outer, rib_inner)
s3d.join(base, rib_outer)
s3d.hole(base, BOSS_DIAMETER, depth=BOSS_DEPTH, on=(0, 0, PLATE_THICKNESS + BOSS_DEPTH))
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(HOLE_COUNT, 1, MOUNT_HOLE_OFFSET).move(y=0, z=PLATE_THICKNESS + RIB_HEIGHT / 2))
s3d.chamfer(base, CHAMFER_DISTANCE)