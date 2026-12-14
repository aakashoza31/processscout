import sand3d as s3d

LEG_LENGTH = 80.0
WIDTH = 30.0
THICKNESS = 5.0
CHAMFER_DIST = 0.5
HOLE_DIAMETER = 3.0
HOLE_SPACING = 12.0
INNER_CUT_RADIUS = 4.0
HOLE_COUNT = 7
FACE_CENTROID_X = 11.2

plate = s3d.extrude("parametric_plate", s3d.poly([(-52.5, -15), (22.5, -15), (22.5, -40), (52.5, -40), (52.5, 40), (22.5, 40), (22.5, 15), (-52.5, 15)], chamfer=CHAMFER_DIST), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, HOLE_COUNT, HOLE_SPACING, HOLE_SPACING).move(x=FACE_CENTROID_X, y=0))
s3d.hole(plate, INNER_CUT_RADIUS * 2, on=(FACE_CENTROID_X + WIDTH / 2, WIDTH / 2))