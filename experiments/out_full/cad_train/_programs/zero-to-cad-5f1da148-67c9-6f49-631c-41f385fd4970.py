import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 5.0
CHAMFER_SIZE = 1.0
FRAME_OUTER_SIZE = 70.0
FRAME_INNER_SIZE = 50.0
FRAME_HEIGHT = 4.0
CENTRAL_HOLE_WIDTH = 30.0
CENTRAL_HOLE_HEIGHT = 30.0
SCREW_HOLE_DIAMETER = 3.0
SCREW_OFFSET = 20.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
RIB_SPACING = 30.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
frame = s3d.extrude("frame", s3d.rect(FRAME_OUTER_SIZE, FRAME_OUTER_SIZE, chamfer=CHAMFER_SIZE), FRAME_HEIGHT, on=base.face("top"))
opening = s3d.extrude("frame opening", s3d.rect(FRAME_INNER_SIZE, FRAME_INNER_SIZE, chamfer=CHAMFER_SIZE), FRAME_HEIGHT, on=base.face("top"))
s3d.cut(frame, opening)
s3d.join(base, frame)
central_tool = s3d.extrude("central opening", s3d.rect(CENTRAL_HOLE_WIDTH, CENTRAL_HOLE_HEIGHT, chamfer=CHAMFER_SIZE), BASE_THICKNESS + FRAME_HEIGHT + RIB_HEIGHT)
central_tool = s3d.at(central_tool, z=-RIB_HEIGHT)
s3d.cut(base, central_tool)
s3d.hole(base, SCREW_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * SCREW_OFFSET, 2 * SCREW_OFFSET))
rib_tool = s3d.extrude("bottom rib", s3d.rect(RIB_WIDTH, RIB_WIDTH, chamfer=CHAMFER_SIZE), RIB_HEIGHT)
ribs = s3d.at(rib_tool, on=s3d.grid(2, 2, 2 * RIB_SPACING, 2 * RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)