import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 15.0
WALL_THICKNESS = 4.0
GUIDE_WIDTH = 10.0
GUIDE_HEIGHT = 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
RIB_COUNT_X = 4
RIB_COUNT_Y = 2
CHAMFER_DISTANCE = 1.0

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
guide_tool = s3d.box("Guide pocket tool", WALL_THICKNESS, GUIDE_WIDTH, GUIDE_HEIGHT)
guide_tool = s3d.at(guide_tool, x=LENGTH / 2 - WALL_THICKNESS / 2, z=HEIGHT / 2)
s3d.cut(part, guide_tool)
rib_tool = s3d.box("Rib pocket tool", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT + CHAMFER_DISTANCE)
rib_tool = s3d.at(rib_tool, z=HEIGHT - (RIB_HEIGHT + CHAMFER_DISTANCE))
rib_frames = s3d.grid(RIB_COUNT_X, RIB_COUNT_Y, RIB_SPACING, RIB_SPACING)
s3d.cut(part, s3d.at(rib_tool, on=rib_frames))
s3d.chamfer(part, CHAMFER_DISTANCE, edges="cut")