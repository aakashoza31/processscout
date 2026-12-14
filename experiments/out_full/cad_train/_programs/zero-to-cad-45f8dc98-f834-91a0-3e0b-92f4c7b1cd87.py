import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 20.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 22.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 15.0
THREAD_CLEARANCE = 0.6
SET_SCREW_HEAD_DIA = 6.0
SET_SCREW_HEAD_DEPTH = 2.5
RIB_THICKNESS = 3.0
RIB_HEIGHT = 12.0
RIB_OFFSET = 8.0
RIB_EXTRUSION = 2.0
EDGE_CHAMFER = 1.0

base = s3d.cylinder("Part", BASE_RADIUS * 2, BASE_HEIGHT)
s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_OFFSET, angle=90))
s3d.hole(base, (BOSS_RADIUS - THREAD_CLEARANCE) * 2, depth=BOSS_HEIGHT, on=base.face("bottom"))
s3d.hole(base, SET_SCREW_HEAD_DIA, depth=SET_SCREW_HEAD_DEPTH, on=base.face("top"))
rib = s3d.at(s3d.box("Top rib", RIB_THICKNESS, RIB_HEIGHT, RIB_EXTRUSION), x=RIB_OFFSET, z=BASE_HEIGHT)
s3d.join(base, rib)
s3d.chamfer(base, EDGE_CHAMFER, angle=30)
