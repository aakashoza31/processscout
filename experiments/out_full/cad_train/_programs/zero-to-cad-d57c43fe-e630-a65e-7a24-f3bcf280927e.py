import sand3d as s3d

TOTAL_LENGTH = 80.0
ARM_WIDTH = 20.0
WEB_THICKNESS = 8.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 6.0
INSERT_DIAMETER = 6.0
INSERT_DEPTH = WEB_THICKNESS + RIB_HEIGHT
INSERT_OFFSET = 10.0
FILLET_RADIUS = 1.0

base = s3d.extrude("base", s3d.rect(TOTAL_LENGTH, ARM_WIDTH), WEB_THICKNESS)
vertical = s3d.extrude("vertical arm", s3d.rect(ARM_WIDTH, TOTAL_LENGTH), WEB_THICKNESS)
s3d.join(base, vertical)
rib = s3d.at(s3d.extrude("central rib", s3d.rect(RIB_WIDTH, ARM_WIDTH), RIB_HEIGHT), z=WEB_THICKNESS)
s3d.join(base, rib)
hole_spacing = TOTAL_LENGTH - 2 * INSERT_OFFSET
horizontal_holes = s3d.grid(2, 1, hole_spacing)
vertical_holes = s3d.grid(2, 1, hole_spacing, on=s3d.Frame().turn(rz=90))
s3d.hole(base, INSERT_DIAMETER, depth=INSERT_DEPTH, on=[*horizontal_holes, *vertical_holes])
s3d.fillet(base, FILLET_RADIUS, edges="side")