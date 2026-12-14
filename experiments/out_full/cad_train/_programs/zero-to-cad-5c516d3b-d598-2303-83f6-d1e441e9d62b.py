import sand3d as s3d

OUTER_LEN = 80.0
OUTER_WID = 50.0
OUTER_HGT = 30.0
WALL = 2.0
RIB_GAP = 2.0
RIB_WIDTH = 1.5
RIB_HEIGHT = 10.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 8.0
HOLE_DIA = 3.0
HOLE_SPACING = 15.0
CHAMFER = 0.5
INNER_LEN = OUTER_LEN - 2 * WALL
INNER_WID = OUTER_WID - 2 * WALL
RIB_COUNT = int(INNER_WID // (RIB_WIDTH + RIB_GAP) + 1)
RIB_SPACING = (INNER_WID + RIB_GAP) / RIB_COUNT

body = s3d.box("enclosure", OUTER_LEN, OUTER_WID, WALL)
wall_x = s3d.at(s3d.box("side wall", WALL, OUTER_WID, OUTER_HGT - WALL), x=-(OUTER_LEN - WALL) / 2, z=WALL)
wall_x_other = s3d.transform(s3d.copy(wall_x), x=OUTER_LEN - WALL)
wall_y = s3d.at(s3d.box("end wall", INNER_LEN, WALL, OUTER_HGT - WALL), y=-(OUTER_WID - WALL) / 2, z=WALL)
wall_y_other = s3d.transform(s3d.copy(wall_y), y=OUTER_WID - WALL)
s3d.join(body, wall_x, wall_x_other, wall_y, wall_y_other)

ribs = s3d.at(s3d.box("interior rib", INNER_LEN, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, RIB_COUNT, 0, RIB_SPACING).move(z=WALL))
s3d.join(body, ribs)

slot_tool = s3d.at(s3d.box("slot cutter", 2 * WALL, SLOT_WIDTH, SLOT_HEIGHT), x=-OUTER_LEN / 2, z=OUTER_HGT / 2 - SLOT_HEIGHT / 2)
s3d.cut(body, slot_tool)
s3d.hole(body, HOLE_DIA, on=s3d.grid(3, 2, HOLE_SPACING, HOLE_SPACING / 2))
s3d.chamfer(body, CHAMFER, angle=20.0)