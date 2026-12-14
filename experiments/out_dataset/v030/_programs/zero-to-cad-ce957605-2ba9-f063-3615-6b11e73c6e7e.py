import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 8.0
CHAMFER = 1.0
INNER_FILLET = 0.5
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_COUNT = 4
TAB_ANGLE_OFFSET = 0.0

part = s3d.cylinder("ring", OUTER_DIAMETER, THICKNESS)
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), on=s3d.ring(TAB_COUNT, OUTER_DIAMETER / 2, start=TAB_ANGLE_OFFSET))
s3d.join(part, tabs)
s3d.hole(part, INNER_DIAMETER)
s3d.chamfer(part, CHAMFER, angle=45)
s3d.fillet(part, INNER_FILLET, edges="bottom")