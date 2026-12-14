import sand3d as s3d

RAIL_WIDTH = 145.0
RAIL_DEPTH = 12.0
PLATE_THICKNESS = 3.5
FINGER_DEPTH = 38.0
HOLE_Y = 19.21

# Rail centred in X; its Y span is 13..25 and the four fingers extend down to -25.
plate = s3d.extrude("RailAndFingers", s3d.rect(RAIL_WIDTH, RAIL_DEPTH), PLATE_THICKNESS)
plate = s3d.at(plate, y=19.0)
# Finger widths and centre coordinates are the measured irregular sketch positions, rounded to 0.01 mm.
fingers = [
    s3d.at(s3d.extrude("finger", s3d.rect(8.00, FINGER_DEPTH), PLATE_THICKNESS), x=-53.50, y=-6.0),
    s3d.at(s3d.extrude("finger", s3d.rect(8.10, FINGER_DEPTH), PLATE_THICKNESS), x=-22.55, y=-6.0),
    s3d.at(s3d.extrude("finger", s3d.rect(8.01, FINGER_DEPTH), PLATE_THICKNESS), x=22.50, y=-6.0),
    s3d.at(s3d.extrude("finger", s3d.rect(8.03, FINGER_DEPTH), PLATE_THICKNESS), x=53.49, y=-6.0),
]
s3d.join(plate, fingers)
# Ten small measured hole centres on the rail centre line.
small_holes = [(-69.5, HOLE_Y), (-59.5, HOLE_Y), (-42.5, HOLE_Y), (-22.5, HOLE_Y), (-5.5, HOLE_Y), (6.5, HOLE_Y), (22.5, HOLE_Y), (42.5, HOLE_Y), (59.5, HOLE_Y), (69.5, HOLE_Y)]
s3d.hole(plate, 2.0, on=small_holes)
# Two larger measured rail holes.
large_holes = [(-32.5, HOLE_Y), (32.5, HOLE_Y)]
s3d.hole(plate, 3.0, on=large_holes)