import sand3d as s3d

BASE_BACK_WIDTH = 80.0
BASE_BACK_HEIGHT = 50.0
BASE_DEPTH = 12.0
FRONT_WIDTH = 60.0
FILLET_RADIUS = 1.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_MARGIN = 5.0
HOLE_DIAMETER = 4.5
HOLE_DEPTH = 8.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0

back = s3d.at(s3d.rect(BASE_BACK_WIDTH, BASE_BACK_HEIGHT, r=FILLET_RADIUS), y=6, z=25, rx=90)
front = s3d.at(s3d.rect(FRONT_WIDTH, BASE_BACK_HEIGHT, r=FILLET_RADIUS), y=-6, z=25, rx=90)
base = s3d.loft("WallMountFootBracketBase", back, front)
rib_x = BASE_BACK_WIDTH / 2 - RIB_MARGIN - RIB_THICKNESS / 2
rib_z = BASE_BACK_HEIGHT - 2 * RIB_MARGIN
right_rib = s3d.at(s3d.box("right rib", RIB_THICKNESS, RIB_HEIGHT, rib_z), x=rib_x, y=2, z=5)
left_rib = s3d.at(s3d.box("left rib", RIB_THICKNESS, RIB_HEIGHT, rib_z), x=-rib_x, y=2, z=5)
s3d.join(base, right_rib, left_rib)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y).move(y=-6, z=25).turn(rx=90))