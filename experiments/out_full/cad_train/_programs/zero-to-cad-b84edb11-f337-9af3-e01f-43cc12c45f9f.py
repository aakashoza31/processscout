import sand3d as s3d

RACK_LENGTH = 80.0
RACK_BASE_HEIGHT = 8.0
TOOTH_HEIGHT = 7.0
TOOTH_PITCH = 10.0
BASE_FILLET_RADIUS = 1.0
THICKNESS = 8.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 5.0

rack = s3d.box("Rack", RACK_LENGTH, RACK_BASE_HEIGHT, THICKNESS)
s3d.transform(rack, y=-(RACK_BASE_HEIGHT + TOOTH_HEIGHT) / 2 + RACK_BASE_HEIGHT / 2)
tooth = s3d.extrude("Tooth", s3d.poly([(-TOOTH_PITCH / 2, 0), (TOOTH_PITCH / 2, 0), (0, TOOTH_HEIGHT)]), THICKNESS)
teeth = s3d.at(tooth, on=s3d.grid(8, 1, TOOTH_PITCH).move(y=(RACK_BASE_HEIGHT - TOOTH_HEIGHT) / 2))
s3d.join(rack, teeth)
s3d.hole(rack, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y - (RACK_BASE_HEIGHT + TOOTH_HEIGHT) / 2))