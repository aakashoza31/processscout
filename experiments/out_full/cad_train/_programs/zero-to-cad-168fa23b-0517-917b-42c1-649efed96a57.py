import sand3d as s3d
OUTER_DIA = 80.0
PLATE_THK = 6.0
HOLE_DIA = 10.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 1.0
CHAMFER = 0.9
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_RADIUS = OUTER_DIA / 2 - 12.0
RIB_THK = 2.0
RIB_HEIGHT = 4.0
RIB_COUNT = 6
base = s3d.cylinder("base", OUTER_DIA, PLATE_THK)
s3d.hole(base, HOLE_DIA, depth=PLATE_THK - GROOVE_DEPTH)
groove = s3d.tube("groove", HOLE_DIA + 2 * GROOVE_WIDTH, HOLE_DIA, GROOVE_DEPTH)
groove = s3d.at(groove, z=PLATE_THK - GROOVE_DEPTH)
s3d.cut(base, groove)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_RADIUS, start=45))
ribs = s3d.extrude("rib", s3d.rect(RIB_THK, RIB_HEIGHT), PLATE_THK)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, OUTER_DIA / 2 - RIB_THK / 2))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER, edges="top")