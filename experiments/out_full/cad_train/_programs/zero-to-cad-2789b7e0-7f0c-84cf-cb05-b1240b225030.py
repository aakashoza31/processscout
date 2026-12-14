import sand3d as s3d

CAP_LENGTH = 70.0
CAP_WIDTH = 50.0
CAP_HEIGHT = 15.0
WALL_THICKNESS = 4.0
CHAMFER_DISTANCE = 1.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 20.0
RIB_EXTRUSION = 5.0

base = s3d.box("Frame", CAP_LENGTH, CAP_WIDTH, CAP_HEIGHT)
base = s3d.at(base, x=-RIB_EXTRUSION / 2)
cavity = s3d.box("Opening cutter", CAP_LENGTH - 2 * WALL_THICKNESS, CAP_WIDTH - 2 * WALL_THICKNESS, CAP_HEIGHT + 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=-RIB_EXTRUSION / 2, z=-WALL_THICKNESS)
s3d.cut(base, cavity)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="side")
rib = s3d.box("Rib", RIB_EXTRUSION, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, x=CAP_LENGTH / 2, z=CAP_HEIGHT / 3)
s3d.join(base, rib)