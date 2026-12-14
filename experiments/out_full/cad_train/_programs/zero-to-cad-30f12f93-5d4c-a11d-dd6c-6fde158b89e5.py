import sand3d as s3d
PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 12.0
COUNTERSINK_ANGLE = 82.0
PERIPHERAL_GROOVE_WIDTH = 6.0
PERIPHERAL_GROOVE_DEPTH = 2.0
RIB_WIDTH = 4.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0

groove_outer_radius = PLATE_DIAMETER / 2 - PERIPHERAL_GROOVE_WIDTH / 2
groove_inner_radius = groove_outer_radius - PERIPHERAL_GROOVE_WIDTH
plate = s3d.cylinder("Plate", PLATE_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, csk=(CENTRAL_HOLE_DIAMETER * 2, COUNTERSINK_ANGLE))
groove_tool = s3d.tube("Groove", groove_outer_radius * 2, groove_inner_radius * 2, PERIPHERAL_GROOVE_DEPTH)
s3d.at(groove_tool, z=PLATE_THICKNESS - PERIPHERAL_GROOVE_DEPTH)
s3d.cut(plate, groove_tool)

def rib(x, y):
    return s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=x, y=y, z=PLATE_THICKNESS)

s3d.join(plate, rib(-17.5, -17.5), rib(-17.5, 12.5), rib(12.5, -17.5))