import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
CHAMFER_DISTANCE = 1.0
FRAME_LEG_THICKNESS = 8.0
FRAME_LEG_HEIGHT = 30.0
FRAME_LEG_LENGTH = 40.0
FRAME_THICKNESS = 6.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 2.0
RIB_LENGTH = BASE_LENGTH - 20.0
SCREW_HOLE_DIAMETER = 5.5
HOLE_OFFSET = 5.0

base = s3d.extrude("Base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_DISTANCE), BASE_THICKNESS)
vertical_x = -BASE_LENGTH / 2 + FRAME_LEG_THICKNESS / 2
vertical_y = -BASE_WIDTH / 2 + FRAME_LEG_HEIGHT / 2
horizontal_x = -BASE_LENGTH / 2 + FRAME_LEG_LENGTH / 2
horizontal_y = -BASE_WIDTH / 2 + FRAME_LEG_THICKNESS / 2
vertical = s3d.at(s3d.box("VerticalLeg", FRAME_LEG_THICKNESS, FRAME_LEG_HEIGHT, FRAME_THICKNESS), x=vertical_x, y=vertical_y, z=BASE_THICKNESS)
horizontal = s3d.at(s3d.box("HorizontalLeg", FRAME_LEG_LENGTH, FRAME_LEG_THICKNESS, FRAME_THICKNESS), x=horizontal_x, y=horizontal_y, z=BASE_THICKNESS)
s3d.join(base, vertical, horizontal)
pocket_width = FRAME_LEG_THICKNESS - 2
pocket_height = FRAME_LEG_HEIGHT / 2 - 2 * HOLE_OFFSET
pocket_depth = FRAME_THICKNESS - 0.01
pocket_y = vertical_y - (FRAME_LEG_HEIGHT / 2 - HOLE_OFFSET)
pocket = s3d.at(s3d.box("Pocket", pocket_width, pocket_height, pocket_depth), x=vertical_x, y=pocket_y, z=BASE_THICKNESS + FRAME_THICKNESS - pocket_depth / 2)
s3d.cut(base, pocket)
rib = s3d.at(s3d.box("UndersideRib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(base, rib)
hole_positions = [(-BASE_LENGTH / 2 + FRAME_LEG_THICKNESS / 2, -BASE_WIDTH / 2 + FRAME_LEG_HEIGHT - HOLE_OFFSET), (-BASE_LENGTH / 2 + FRAME_LEG_LENGTH - HOLE_OFFSET, -BASE_WIDTH / 2 + FRAME_LEG_THICKNESS / 2)]
s3d.hole(base, SCREW_HOLE_DIAMETER, on=hole_positions)
