import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 10.0
SHOULDER_RADIUS = 6.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 40.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_DEPTH = 5.0
RIB_OFFSET_X = 0.0
RIB_OFFSET_Y = -5.0
POCKET_WIDTH = JAW_LENGTH - 10
POCKET_HEIGHT = JAW_THICKNESS - 2

jaw = s3d.box("Jaw", JAW_LENGTH, JAW_HEIGHT, JAW_THICKNESS)
s3d.chamfer(jaw, CHAMFER_SIZE, edges="side")
# The front-facing long upper shoulder is softened as a broad round.
s3d.fillet(jaw, SHOULDER_RADIUS, edges="top")
s3d.hole(jaw, HOLE_DIAMETER, on=[(JAW_LENGTH / 2 - HOLE_SPACING / 2, JAW_HEIGHT / 2), (-JAW_LENGTH / 2 + HOLE_SPACING / 2, JAW_HEIGHT / 2)])
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), x=RIB_OFFSET_X, y=RIB_OFFSET_Y - RIB_DEPTH / 2, z=JAW_THICKNESS / 2 - RIB_HEIGHT / 2)
s3d.join(jaw, rib)
pocket_depth = JAW_THICKNESS / 2
pocket_cutter_depth = pocket_depth + JAW_THICKNESS
pocket = s3d.at(s3d.box("Pocket cutter", POCKET_WIDTH, POCKET_HEIGHT, pocket_cutter_depth), z=-JAW_THICKNESS / 4)
s3d.cut(jaw, pocket)