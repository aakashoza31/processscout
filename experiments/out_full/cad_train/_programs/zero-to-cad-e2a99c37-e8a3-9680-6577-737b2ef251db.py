import sand3d as s3d
PLATE_THICKNESS = 5
LEG_A_LENGTH = 80
LEG_B_LENGTH = 60
LEG_WIDTH = 20
RIB_HEIGHT = 3
RIB_WIDTH = 10
CHAMFER_SIZE = 2
HOLE_DIAMETER = 5
HOLE_OFFSET = 10

plate = s3d.extrude("plate", s3d.rect(LEG_A_LENGTH, LEG_B_LENGTH), PLATE_THICKNESS)
opening = s3d.at(s3d.box("opening", LEG_A_LENGTH - LEG_WIDTH, LEG_B_LENGTH - LEG_WIDTH, PLATE_THICKNESS), x=LEG_WIDTH / 2, y=LEG_WIDTH / 2)
s3d.cut(plate, opening)
rib = s3d.at(s3d.box("rib", LEG_A_LENGTH - 2 * HOLE_OFFSET, RIB_WIDTH, RIB_HEIGHT), x=HOLE_OFFSET, y=(LEG_B_LENGTH - RIB_WIDTH) / 2, z=-RIB_HEIGHT)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 5, py=(LEG_B_LENGTH - 2 * HOLE_OFFSET) / 4).move(x=LEG_WIDTH / 2, y=HOLE_OFFSET), depth=PLATE_THICKNESS + RIB_HEIGHT)