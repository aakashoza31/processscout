import sand3d as s3d
WIDTH = 914.4
STRAIGHT_HEIGHT = 304.8
PLATE_THICKNESS = 6.35
FILLET_RADIUS = 50.8
TOP_ARC_RADIUS = WIDTH
HOLE_DIAMETER = 28.575
HOLE_SPACING = 41.275
HOLE_ROW_HEIGHT = 50.8

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (WIDTH / 2, -WIDTH / 2),
    (-WIDTH / 2, -WIDTH / 2),
    (-WIDTH / 2, STRAIGHT_HEIGHT - WIDTH / 2),
    s3d.arc(center=(-WIDTH / 2 + FILLET_RADIUS, STRAIGHT_HEIGHT - WIDTH / 2), r=FILLET_RADIUS, start=180, end=135),
    s3d.arc(center=(0, -WIDTH), r=TOP_ARC_RADIUS, start=135, end=45),
    s3d.arc(center=(WIDTH / 2 - FILLET_RADIUS, STRAIGHT_HEIGHT - WIDTH / 2), r=FILLET_RADIUS, start=45, end=0),
]), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(5, 1, HOLE_SPACING).move(y=HOLE_ROW_HEIGHT - WIDTH / 2))