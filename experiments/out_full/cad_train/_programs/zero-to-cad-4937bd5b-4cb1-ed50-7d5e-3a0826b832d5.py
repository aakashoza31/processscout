import sand3d as s3d

OUTER_DIA = 60.0
CAP_H = 15.0
CHAMFER = 1.0
BOSS_DIA = 30.0
BOSS_H = 8.0
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 2.0
GROOVE_CENTER_Z = BOSS_H / 2.0
GROOVE_RADIUS = (BOSS_DIA / 2.0) + GROOVE_WIDTH / 2.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 10.0
RIB_HEIGHT = CAP_H * 0.6
RIB_COUNT = 4
VENT_WIDTH = 5.0
VENT_HEIGHT = 2.0
VENT_DEPTH = 2.0
VENT_COUNT = 6
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 12.0

cap = s3d.cylinder("Cap", OUTER_DIA, CAP_H)
s3d.cut(cap, s3d.at(s3d.cylinder("Groove cutter", GROOVE_RADIUS * 2, GROOVE_DEPTH), z=GROOVE_CENTER_Z))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), x=OUTER_DIA / 2 - RIB_THICKNESS / 2, z=0)
s3d.join(cap, s3d.at(rib, on=s3d.ring(RIB_COUNT, 0, start=0)))
s3d.hole(cap, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET))
s3d.chamfer(cap, CHAMFER, edges="top")