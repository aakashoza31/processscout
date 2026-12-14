import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
OUTER_FILLET_RADIUS = 3.0
HOLE_DIAMETER = 6.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
HOLE_MARGIN = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
RIB_CHAMFER = 0.8

plate = s3d.extrude("ParametricPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=OUTER_FILLET_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=-HOLE_SPACING_Y / 4))
vertical_ribs = s3d.at(s3d.extrude("VerticalRib", s3d.rect(RIB_WIDTH, PLATE_WIDTH - 2 * HOLE_MARGIN, chamfer=RIB_CHAMFER), RIB_HEIGHT), on=s3d.grid(4, 1, RIB_WIDTH + RIB_SPACING).move(x=-4))
horizontal_ribs = s3d.at(s3d.extrude("HorizontalRib", s3d.rect(PLATE_LENGTH - 2 * HOLE_MARGIN, RIB_WIDTH, chamfer=RIB_CHAMFER), RIB_HEIGHT), on=s3d.grid(2, 1, RIB_WIDTH + RIB_SPACING).move(y=-5))
s3d.join(plate, vertical_ribs, horizontal_ribs)