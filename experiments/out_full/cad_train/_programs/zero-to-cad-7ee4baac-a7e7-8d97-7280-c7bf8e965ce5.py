import sand3d as s3d

RAIL_LENGTH = 90.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 15.0
POCKET_DIAMETER = 12.0
POCKET_DEPTH = 8.0
FILLET_RADIUS = 2.0
INSERT_COUNT = 4
INSERT_SPACING = 20.0
INSERT_DIAMETER = 5.0
INSERT_DEPTH = 10.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 4.0
RIB_DEPTH = 2.0

base = s3d.box("base", RAIL_WIDTH, RAIL_HEIGHT, RAIL_LENGTH)
s3d.at(base, y=-RIB_HEIGHT / 2)
s3d.hole(base, POCKET_DIAMETER, depth=POCKET_DEPTH, on=base.face("top"))
hole_frames = s3d.grid(1, INSERT_COUNT, 0, INSERT_SPACING, on=s3d.Frame((RAIL_WIDTH / 2, -RIB_HEIGHT / 2, RAIL_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1))).move(z=-(INSERT_COUNT - 1) * INSERT_SPACING / 2)
s3d.hole(base, INSERT_DIAMETER, depth=INSERT_DEPTH, on=hole_frames)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RAIL_LENGTH)
left_rib = s3d.at(s3d.copy(rib), x=-RAIL_WIDTH / 2 + RIB_THICKNESS / 2, y=RAIL_HEIGHT / 2 + RIB_HEIGHT / 2 - RIB_HEIGHT / 2, z=0)
right_rib = s3d.at(rib, x=RAIL_WIDTH / 2 - RIB_THICKNESS / 2, y=RAIL_HEIGHT / 2 + RIB_HEIGHT / 2 - RIB_HEIGHT / 2, z=0)
s3d.join(base, left_rib, right_rib)