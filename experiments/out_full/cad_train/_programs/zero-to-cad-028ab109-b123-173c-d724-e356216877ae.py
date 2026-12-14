import sand3d as s3d

PLATE_SIZE = 80
PLATE_THICKNESS = 6
CORNER_RADIUS = 5
CHAMFER_DIM = 0.8
BOLT_CIRCLE_RADIUS = 30
HOLE_DIA = 5
HOLE_COUNT = 6
EMBOSS_WIDTH = 30
EMBOSS_HEIGHT = 3
EMBOSS_CORNER = 2
EMBOSS_INNER_DIA = 10
RIB_HEIGHT = 2
RIB_THICKNESS = 2
RIB_OFFSET = PLATE_SIZE / 2 - CORNER_RADIUS - RIB_THICKNESS / 2
RIB_LENGTH = PLATE_SIZE - 2 * CORNER_RADIUS

plate = s3d.extrude("plate", s3d.rect(PLATE_SIZE, PLATE_SIZE, r=CORNER_RADIUS), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIA, on=s3d.ring(HOLE_COUNT, BOLT_CIRCLE_RADIUS))
boss = s3d.at(s3d.extrude("boss", s3d.rect(EMBOSS_WIDTH, EMBOSS_WIDTH, r=EMBOSS_CORNER), EMBOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, boss)
s3d.hole(plate, EMBOSS_INNER_DIA)
rib_right = s3d.at(s3d.box("right rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), x=RIB_OFFSET, z=PLATE_THICKNESS)
rib_left = s3d.at(s3d.box("left rib", RIB_THICKNESS, RIB_LENGTH, RIB_HEIGHT), x=-RIB_OFFSET, z=PLATE_THICKNESS)
rib_top = s3d.at(s3d.box("top rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=RIB_OFFSET, z=PLATE_THICKNESS)
rib_bottom = s3d.at(s3d.box("bottom rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=-RIB_OFFSET, z=PLATE_THICKNESS)
s3d.join(plate, rib_right, rib_left, rib_top, rib_bottom)
s3d.chamfer(plate, CHAMFER_DIM, edges="side", angle=89.9)
