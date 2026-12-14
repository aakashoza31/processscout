import sand3d as s3d

RACK_LENGTH = 80.0
RACK_WIDTH = 20.0
RACK_THICKNESS = 8.0
TOOTH_PITCH = 10.0
TOOTH_HEIGHT = 6.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.5
HALF_TOOTH_PITCH = TOOTH_PITCH / 2

base = s3d.at(s3d.extrude("rack", s3d.rect(RACK_LENGTH, RACK_WIDTH), RACK_THICKNESS), y=-2.81)
teeth = s3d.extrude("tooth", s3d.poly([(-HALF_TOOTH_PITCH, 0), (0, TOOTH_HEIGHT), (HALF_TOOTH_PITCH, 0)], chamfer=CHAMFER_SIZE), RACK_THICKNESS)
teeth = s3d.at(teeth, on=s3d.grid(8, 1, TOOTH_PITCH).move(y=7.19))
s3d.join(base, teeth)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING).move(y=-1.97))