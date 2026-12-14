import sand3d as s3d

SHAFT_DIAMETER = 20.0
COLLAR_WIDTH = 30.0
OUTER_DIAMETER = 50.0
WALL_THICKNESS = (OUTER_DIAMETER - SHAFT_DIAMETER) / 2.0
BOTTOM_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNTING_HOLE_DIA = 4.0
MOUNTING_HOLE_SPACING = 20.0
MOUNTING_HOLE_OFFSET = 8.0
BLIND_HOLE_DEPTH = COLLAR_WIDTH - 5.0
SET_SCREW_HOLE_DIA = 5.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = WALL_THICKNESS * 0.6

collar = s3d.cylinder("collar", OUTER_DIAMETER, COLLAR_WIDTH)
s3d.chamfer(collar, CHAMFER_DISTANCE, edges="top bottom", angle=30.0)
s3d.hole(collar, SHAFT_DIAMETER, depth=BLIND_HOLE_DEPTH, on=collar.face("top"))
screw_tool = s3d.at(s3d.cylinder("set_screw_tool", SET_SCREW_HOLE_DIA, COLLAR_WIDTH + 2.0), x=OUTER_DIAMETER / 2.0 - (COLLAR_WIDTH + 2.0) / 2.0, z=COLLAR_WIDTH / 2.0, ry=90.0)
s3d.cut(collar, screw_tool)
mount_tools = s3d.at(s3d.cylinder("mount_tool", MOUNTING_HOLE_DIA, COLLAR_WIDTH + 2.0), x=OUTER_DIAMETER / 2.0 - MOUNTING_HOLE_OFFSET - (COLLAR_WIDTH + 2.0) / 2.0, y=0.0, z=COLLAR_WIDTH / 2.0, ry=90.0)
mount_tools = s3d.at(mount_tools, on=s3d.grid(1, 2, 0.0, MOUNTING_HOLE_SPACING))
s3d.cut(collar, mount_tools)
rib = s3d.at(s3d.cylinder("rib", SHAFT_DIAMETER + RIB_THICKNESS, RIB_HEIGHT), z=COLLAR_WIDTH)
s3d.join(collar, rib)