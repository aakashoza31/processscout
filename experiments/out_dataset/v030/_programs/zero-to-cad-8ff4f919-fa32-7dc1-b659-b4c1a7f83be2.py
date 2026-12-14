import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
GAP_BETWEEN = 2.0
HOLE_CIRCUMRADIUS = 8.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 25.0
CHAMFER_DISTANCE = 0.5
PILLAR_RADIUS = 3.0

plate1 = s3d.extrude("plate1", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
plate2 = s3d.at(s3d.extrude("plate2", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS), z=PLATE_THICKNESS + GAP_BETWEEN)
hole_profile = s3d.polygon(5, HOLE_CIRCUMRADIUS * 2)
frames1 = s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=plate1.face("top"))
frames2 = s3d.grid(3, 2, HOLE_SPACING_X, HOLE_SPACING_Y, on=plate2.face("top")).move(x=HOLE_SPACING_X / 2, y=HOLE_SPACING_Y / 2)
s3d.pocket(plate1, hole_profile, on=frames1)
s3d.pocket(plate2, hole_profile, on=frames2)
pillar_height = PLATE_THICKNESS * 2 + GAP_BETWEEN
pillar = s3d.at(s3d.cylinder("pillar", PILLAR_RADIUS * 2, pillar_height), z=PLATE_THICKNESS / 2)
s3d.join(plate1, plate2, pillar)