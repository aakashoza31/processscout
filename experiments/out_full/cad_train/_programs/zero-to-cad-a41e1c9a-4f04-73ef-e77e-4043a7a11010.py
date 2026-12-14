import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 80
PLATE_THICKNESS = 5
TR_TOP_WIDTH = 20
TR_BOTTOM_WIDTH = 40
TR_HEIGHT = 30
TR_OFFSET_Y = 10
HOLE_DIAMETER = 5
HOLE_SPACING = 25
HOLE_COUNT = 4
CHAMFER_SIZE = 0.7
FILLET_RADIUS = 2
RIB_WIDTH = 15
RIB_HEIGHT = 20
RIB_THICKNESS = 5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=FILLET_RADIUS), PLATE_THICKNESS)
trapezoid = s3d.poly([(-TR_BOTTOM_WIDTH / 2, TR_OFFSET_Y), (TR_BOTTOM_WIDTH / 2, TR_OFFSET_Y), (TR_TOP_WIDTH / 2, TR_OFFSET_Y + TR_HEIGHT), (-TR_TOP_WIDTH / 2, TR_OFFSET_Y + TR_HEIGHT)])
trapezoid_tool = s3d.extrude("Trapezoid cutter", trapezoid, PLATE_THICKNESS * 3).move if False else s3d.at(s3d.extrude("Trapezoid cutter", trapezoid, PLATE_THICKNESS * 3), z=-PLATE_THICKNESS)
s3d.cut(plate, trapezoid_tool)

rib = s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
rib_left = s3d.at(s3d.copy(rib), x=-PLATE_WIDTH / 2 + RIB_WIDTH / 2, z=PLATE_THICKNESS)
rib_right = s3d.at(rib, x=PLATE_WIDTH / 2 - RIB_WIDTH / 2, z=PLATE_THICKNESS)
s3d.join(plate, rib_left, rib_right)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top")

hole_y = -PLATE_DEPTH / 2 + 12
hole_x_start = -((HOLE_COUNT - 1) * HOLE_SPACING) / 2 - ((HOLE_COUNT - 1) * HOLE_SPACING) / 2
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=hole_y).move(x=hole_x_start), depth=PLATE_THICKNESS * 3)