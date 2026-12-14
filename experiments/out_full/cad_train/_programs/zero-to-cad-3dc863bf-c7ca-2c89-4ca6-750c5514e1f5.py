import sand3d as s3d

RAIL_LENGTH = 80.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 12.0
WALL_THICKNESS = 3.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 4.0
KEYWAY_LENGTH = 60.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 40.0
POCKET_WIDTH = 20.0
POCKET_DEPTH = 2.0
POCKET_LENGTH = 40.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0

rail = s3d.at(s3d.box("Rail", RAIL_LENGTH, RAIL_WIDTH, RAIL_HEIGHT), x=1.25, z=34.0)
s3d.hole(rail, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(x=1.25, z=46.0), depth=RAIL_HEIGHT)
pocket_tool = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_LENGTH, POCKET_DEPTH + RAIL_HEIGHT), x=1.25, z=43.0)
s3d.cut(rail, pocket_tool)
keyway_tool = s3d.at(s3d.box("Keyway cutter", RAIL_LENGTH, KEYWAY_DEPTH, KEYWAY_WIDTH), x=-38.75, y=11.5, z=37.0)
s3d.cut(rail, keyway_tool)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RAIL_LENGTH), x=-38.75, y=-13.5)
s3d.join(rail, rib)