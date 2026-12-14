import sand3d as s3d
OUTER_RADIUS = 13
INNER_RADIUS = 10
TUBE_LENGTH = 25
HOLE_DIAMETER = 6.5
HOLE_HEIGHT = 10

tube = s3d.tube("Tube", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, TUBE_LENGTH)
s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, 0, HOLE_HEIGHT), normal=(0, 1, 0)))