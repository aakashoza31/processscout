import sand3d as s3d

OUTER_DIAMETER = 215
HOLE_DIAMETER = 9
THICKNESS = 3
OFFSET_DISTANCE = 25

plate = s3d.extrude("ParametricDisk", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER)