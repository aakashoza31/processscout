import sand3d as s3d

CAP_OUTER_DIA = 40.0
CAP_HEIGHT = 15.0
WALL_THICKNESS = 3.0
CUTOUT_WIDTH = 12.0
CUTOUT_HEIGHT = 6.0
CUTOUT_DEPTH = 8.0
THREAD_DIA = 8.0
THREAD_DEPTH = 10.0
CHAMFER_SIZE = 0.8
VENT_DIA = 2.0
VENT_SPACING_ANGLE = 30.0

cap = s3d.at(s3d.cylinder("Cap", CAP_OUTER_DIA, CAP_HEIGHT), x=-0.0244)
s3d.cut(cap, s3d.cylinder("Inner bore", CAP_OUTER_DIA - 2 * WALL_THICKNESS, CAP_HEIGHT + WALL_THICKNESS))
side = s3d.box("Side cutout", CUTOUT_DEPTH + WALL_THICKNESS, CUTOUT_WIDTH, CUTOUT_HEIGHT)
s3d.cut(cap, s3d.at(side, x=CAP_OUTER_DIA / 2 - CUTOUT_DEPTH / 2 - 0.0244, z=(CAP_HEIGHT - CUTOUT_HEIGHT) / 2))
vent_depth = WALL_THICKNESS / 2
vent_tool = s3d.cylinder("Vent cutter", VENT_DIA, vent_depth + WALL_THICKNESS)
vent_tools = s3d.at(vent_tool, on=s3d.ring(12, CAP_OUTER_DIA / 2 - vent_depth / 2), rx=90, x=-0.0244, z=CAP_HEIGHT / 2)
s3d.cut(cap, vent_tools)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)