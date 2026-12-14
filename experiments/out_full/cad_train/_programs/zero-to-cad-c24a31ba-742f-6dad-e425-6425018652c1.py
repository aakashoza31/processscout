import sand3d as s3d

OUTER_DIAMETER = 80.0
SHELL_THICKNESS = 4.0
HEIGHT = 30.0
HELIX_PITCH = 5.0
HELIX_RADIUS = OUTER_DIAMETER / 2 - SHELL_THICKNESS / 2
TRIANGLE_SIDE = 2.5
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30.0
SIDE_CUT_WIDTH = 20.0
SIDE_CUT_DEPTH = 4.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 8.0
RIB_COUNT = 3

part = s3d.cylinder("Shell", OUTER_DIAMETER, HEIGHT)
cavity_height = HEIGHT - 2 * SHELL_THICKNESS
cavity = s3d.at(s3d.cylinder("Interior cavity", OUTER_DIAMETER - 2 * SHELL_THICKNESS, cavity_height), z=SHELL_THICKNESS)
s3d.cut(part, cavity)
s3d.chamfer(part, CHAMFER_SIZE, edges="top", angle=30)
s3d.hole(part, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
side_cutter = s3d.at(s3d.box("Side cut", SIDE_CUT_WIDTH, SIDE_CUT_DEPTH, HEIGHT + SHELL_THICKNESS), x=OUTER_DIAMETER / 2 - SIDE_CUT_DEPTH / 2)
s3d.cut(part, side_cutter)

def rib(angle):
    tool = s3d.box("Internal rib", RIB_WIDTH, RIB_THICKNESS, cavity_height)
    return s3d.at(tool, z=SHELL_THICKNESS, rz=angle)
ribs = [rib(360 / RIB_COUNT * i) for i in range(RIB_COUNT)]
s3d.join(part, ribs)
helix_path = s3d.helix(2 * HELIX_RADIUS, HELIX_PITCH, HEIGHT)
helix_tool = s3d.wire("Helical groove cutter", helix_path, TRIANGLE_SIDE / 2)
s3d.cut(part, helix_tool)