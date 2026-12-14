import sand3d as s3d
OVERALL_WIDTH = 30.0
OVERALL_HEIGHT = 40.0
WALL_THICKNESS = 3.0
FLANGE_WIDTH = 5.0
LENGTH = 80.0
CHAMFER_SIZE = 0.7
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 25.0

cavity_width = OVERALL_WIDTH - FLANGE_WIDTH
cavity_height = OVERALL_HEIGHT - 2 * WALL_THICKNESS
channel = s3d.extrude("channel", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, chamfer=CHAMFER_SIZE), LENGTH)
cavity = s3d.at(s3d.box("cavity", cavity_width + CHAMFER_SIZE / 10, cavity_height, LENGTH + CHAMFER_SIZE / 5), x=FLANGE_WIDTH / 2)
s3d.cut(channel, cavity)
s3d.hole(channel, HOLE_DIAMETER, on=s3d.Frame((-OVERALL_WIDTH / 2, 0, HOLE_SPACING / 2), normal=(1, 0, 0)))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, LENGTH), x=(-OVERALL_WIDTH + FLANGE_WIDTH) / 2 + RIB_WIDTH / 2, y=OVERALL_HEIGHT / 2 - RIB_HEIGHT / 2)
s3d.join(channel, rib)