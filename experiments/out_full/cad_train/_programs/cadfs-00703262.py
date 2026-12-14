import sand3d as s3d
PLATE_RADIUS = 165.1
THICKNESS = 10.16
EXTRUSION_OFFSET = 25.4
ARM_WIDTH = 10.16
ARM_END_RADIUS = 203.12
FLANGE_HALF_WIDTH = 25.4
FLANGE_INNER_RADIUS = 198.04
CORNER_RADIUS = 2.54
plate = s3d.cylinder("Circular plate", PLATE_RADIUS * 2, THICKNESS)
bridge_length = ARM_END_RADIUS - PLATE_RADIUS + 8
bridge_center_r = (PLATE_RADIUS + ARM_END_RADIUS) / 2
bridges = s3d.at(s3d.box("Radial bridge", bridge_length, ARM_WIDTH, THICKNESS), on=s3d.ring(4, 0), x=bridge_center_r)
flange_profile = s3d.rect(ARM_END_RADIUS - FLANGE_INNER_RADIUS, FLANGE_HALF_WIDTH * 2, r=CORNER_RADIUS)
flanges = s3d.at(s3d.extrude("End flange", flange_profile, THICKNESS), on=s3d.ring(4, 0), x=(ARM_END_RADIUS + FLANGE_INNER_RADIUS) / 2)
s3d.join(plate, bridges, flanges)