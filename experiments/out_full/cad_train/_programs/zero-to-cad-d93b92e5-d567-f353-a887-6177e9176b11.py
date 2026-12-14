import sand3d as s3d
OVERALL_ARM_LENGTH = 80.0
ARM_WIDTH = 15.0
SHEET_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 20.0
FILLET_RADIUS = 0.5
BOLT_HOLE_DIAMETER = 5.0
BOLT_PATTERN_RADIUS = 30.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 2.0
half_arm = OVERALL_ARM_LENGTH / 2
half_width = ARM_WIDTH / 2
rib_length = OVERALL_ARM_LENGTH - ARM_WIDTH
rib_center_offset = half_arm - RIB_THICKNESS / 2
body = s3d.extrude("CrossBody", s3d.poly([(-half_width,-half_arm),(half_width,-half_arm),(half_width,-half_width),(half_arm,-half_width),(half_arm,half_width),(half_width,half_width),(half_width,half_arm),(-half_width,half_arm),(-half_width,half_width),(-half_arm,half_width),(-half_arm,-half_width),(-half_width,-half_width)], fillet=FILLET_RADIUS), SHEET_THICKNESS)
body = s3d.at(body, z=rib_length/2)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.hole(body, BOLT_HOLE_DIAMETER, on=s3d.ring(4, BOLT_PATTERN_RADIUS))
ribs = s3d.box("rib", RIB_HEIGHT, RIB_THICKNESS, rib_length)
ribs = s3d.at(ribs, on=s3d.ring(4, rib_center_offset))
s3d.join(body, ribs)