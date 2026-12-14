import sand3d as s3d

PLATE_RADIUS = 53.95
PLATE_THICKNESS = 4.763
HALF_WIDTH = 38.1
HALF_HEIGHT = 19.05
CORNER_RADIUS = 6.35
HOLE_DIAMETER = 6.7564
HOLE_OFFSET = 33.95

plate = s3d.cylinder("Plate", PLATE_RADIUS * 2, PLATE_THICKNESS)
opening = s3d.extrude("Opening cutter", s3d.rect(HALF_WIDTH * 2, HALF_HEIGHT * 2, r=CORNER_RADIUS), PLATE_THICKNESS + 2)
opening = s3d.at(opening, z=-1)
plate = s3d.cut(plate, opening)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_OFFSET, start=45))