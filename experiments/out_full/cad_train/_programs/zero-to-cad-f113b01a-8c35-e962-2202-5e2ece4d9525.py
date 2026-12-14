import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_HEIGHT = 30.0
PLATE_THICKNESS = 6.0
TAB_WIDTH = 5.0
TAB_HEIGHT = 10.0
PAD_RADIUS = 10.0
PAD_DEPTH = 2.0
TAP_HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 3.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0

plate = s3d.extrude("plate", s3d.poly([(-42.5, -15), (37.5, -15), (37.5, -5), (42.5, -5), (42.5, 5), (37.5, 5), (37.5, 15), (-42.5, 15)], chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
s3d.pocket(plate, s3d.circle(PAD_RADIUS * 2), depth=PAD_DEPTH, on=plate.face("top").move(x=22.5))
s3d.hole(plate, TAP_HOLE_DIAMETER, on=(22.5, 0), cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(5, 1, RIB_SPACING).move(x=-8.5), z=PLATE_THICKNESS)
s3d.join(plate, ribs)