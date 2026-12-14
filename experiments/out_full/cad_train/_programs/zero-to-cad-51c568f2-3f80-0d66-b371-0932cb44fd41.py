import sand3d as s3d

OUTER_WIDTH = 60.0
OUTER_LENGTH = 40.0
BASE_THICKNESS = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 5.0
RIB_DEPTH = 3.0
RIB_SPACING = 5.0
CENTRAL_HOLE_DIAMETER = 12.0
TOP_CHAMFER = 0.5

base = s3d.box("Base", OUTER_WIDTH, OUTER_LENGTH, BASE_THICKNESS)
s3d.hole(base, CENTRAL_HOLE_DIAMETER)
s3d.chamfer(base, TOP_CHAMFER, edges="top")

rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_DEPTH)
ribs_x_plus = s3d.at(s3d.copy(rib), on=s3d.grid(1, 3, 0, RIB_WIDTH + RIB_SPACING).move(x=OUTER_WIDTH / 2 + RIB_DEPTH / 2, y=-4), z=BASE_THICKNESS / 2)
ribs_x_minus = s3d.at(s3d.copy(rib), on=s3d.grid(1, 3, 0, RIB_WIDTH + RIB_SPACING).move(x=-(OUTER_WIDTH / 2 + RIB_DEPTH / 2), y=-4), z=BASE_THICKNESS / 2)
ribs_y_plus = s3d.at(s3d.copy(rib), on=s3d.grid(6, 1, RIB_WIDTH + RIB_SPACING).move(x=-0.5, y=OUTER_LENGTH / 2 + RIB_DEPTH / 2), z=BASE_THICKNESS / 2)
ribs_y_minus = s3d.at(rib, on=s3d.grid(6, 1, RIB_WIDTH + RIB_SPACING).move(x=-0.5, y=-(OUTER_LENGTH / 2 + RIB_DEPTH / 2)), z=BASE_THICKNESS / 2)
s3d.join(base, ribs_x_plus, ribs_x_minus, ribs_y_plus, ribs_y_minus)
