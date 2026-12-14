import sand3d as s3d

MAJOR_RADIUS = 40
MINOR_RADIUS = 16.5
PLATE_THICKNESS = 12
BASE_OFFSET = 25
EDGE_FILLET_RADIUS = 3
HOLE_SPACING_FROM_CENTER = 26
HOLE_RADIUS = 4
SLOT_HALF_WIDTH = 7.5
SLOT_INNER_Y = 2
SLOT_OUTER_Y = 7
RECT_CENTER_X = -17
RECT_HALF_WIDTH_X = 3
RECT_HALF_HEIGHT_Y = 6.5

plate = s3d.extrude("elliptical plate", s3d.ellipse(2 * MAJOR_RADIUS, 2 * MINOR_RADIUS), PLATE_THICKNESS)
s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="top")
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 1, 2 * HOLE_SPACING_FROM_CENTER))
top = plate.face("top")
s3d.pocket(plate, s3d.rect(2 * SLOT_HALF_WIDTH, SLOT_OUTER_Y - SLOT_INNER_Y), depth=PLATE_THICKNESS,
           on=[top.move(y=-(SLOT_INNER_Y + SLOT_OUTER_Y) / 2), top.move(y=(SLOT_INNER_Y + SLOT_OUTER_Y) / 2)])
s3d.pocket(plate, s3d.rect(2 * RECT_HALF_WIDTH_X, 2 * RECT_HALF_HEIGHT_Y), depth=PLATE_THICKNESS,
           on=top.move(x=RECT_CENTER_X))