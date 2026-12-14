import sand3d as s3d
JAW_LENGTH = 80
JAW_WIDTH = 40
JAW_THICKNESS = 8
CAVITY_LENGTH = 60
CAVITY_WIDTH = 20
CAVITY_DEPTH = JAW_THICKNESS - 2
HOLE_DIAMETER = 5
HOLE_DEPTH = CAVITY_DEPTH - 1
HOLE_SPACING = 20
RIB_HEIGHT = 2
RIB_WIDTH = 5
CHAMFER_SIZE = 0.5
NUM_HOLES = 3

jaw = s3d.box("Jaw", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
s3d.pocket(jaw, s3d.rect(CAVITY_LENGTH, CAVITY_WIDTH), depth=CAVITY_DEPTH, on=jaw.face("top"))
s3d.hole(jaw, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=0))
lengthwise_rib = s3d.at(s3d.box("Lengthwise rib", JAW_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(jaw, lengthwise_rib)
crosswise_rib = s3d.at(s3d.box("Crosswise rib", RIB_WIDTH, JAW_WIDTH - 2 * RIB_WIDTH, RIB_HEIGHT), z=-2 * RIB_HEIGHT)
s3d.join(jaw, crosswise_rib)
s3d.chamfer(jaw, CHAMFER_SIZE, edges="all", angle=1)