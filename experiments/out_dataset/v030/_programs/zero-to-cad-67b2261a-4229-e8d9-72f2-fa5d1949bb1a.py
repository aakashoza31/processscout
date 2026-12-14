import sand3d as s3d

CAP_DIAMETER = 80.0
CAP_THICKNESS = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 5.0
GROOVE_OUTER_DIA = 70.0
GROOVE_WIDTH = 5.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 25.0
MOUNT_HOLE_COUNT = 4
CHAMFER_SIZE = 0.5
FILLET_RADIUS = 1.0
VENT_WIDTH = 10.0
VENT_HEIGHT = 3.0
VENT_DEPTH = 2.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 2.0
RIB_SPACING = 15.0

cap = s3d.cylinder("Cap", CAP_DIAMETER, CAP_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=CAP_THICKNESS)
s3d.join(cap, boss)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_DEPTH), z=CAP_THICKNESS)
ribs = s3d.at(ribs, on=s3d.grid(2, 1, 2 * RIB_SPACING))
ribs_y = s3d.at(s3d.box("Rib Y", RIB_HEIGHT, RIB_WIDTH, RIB_DEPTH), z=CAP_THICKNESS)
ribs_y = s3d.at(ribs_y, on=s3d.grid(1, 2, 0, 2 * RIB_SPACING))
s3d.join(cap, ribs, ribs_y)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, HOLE_OFFSET))
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)
s3d.fillet(cap, FILLET_RADIUS, edges="top")