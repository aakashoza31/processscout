import sand3d as s3d
JAW_LENGTH = 80.0
JAW_HEIGHT = 20.0
JAW_WIDTH = 30.0
SHELL_THICKNESS = 2.0
RIB_LENGTH = 60.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
CLEARANCE_HOLE_DIAMETER = 6.0
CLEARANCE_HOLE_OFFSET_X = 10.0
CLEARANCE_HOLE_OFFSET_Y = 5.0
CHAMFER_DISTANCE = 0.5
profile = s3d.poly([(0, 0), (JAW_LENGTH, 0), (JAW_LENGTH, JAW_HEIGHT), (JAW_LENGTH * 0.5, JAW_HEIGHT + 10), (0, JAW_HEIGHT)])
jaw = s3d.extrude("Jaw", profile, JAW_WIDTH)
inner = s3d.offset(profile, -SHELL_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity", inner, JAW_WIDTH - 2 * SHELL_THICKNESS), z=SHELL_THICKNESS)
jaw = s3d.cut(jaw, cavity)
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), x=JAW_LENGTH * 0.5, y=JAW_HEIGHT * 0.5, z=-RIB_HEIGHT)
jaw = s3d.join(jaw, rib)
s3d.hole(jaw, CLEARANCE_HOLE_DIAMETER, on=(CLEARANCE_HOLE_OFFSET_X, CLEARANCE_HOLE_OFFSET_Y))
s3d.chamfer(jaw, CHAMFER_DISTANCE, edges="side")