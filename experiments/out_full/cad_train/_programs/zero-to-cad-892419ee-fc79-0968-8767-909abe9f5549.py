import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 8.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 3.0
RIB_SPACING = 5.0
BORE_DIAMETER = 6.0
HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 5.0
COUNTERSINK_ANGLE = 82.0
MARGIN = 10.0
CHAMFER_SIZE = 0.5

part = s3d.box("Leaf", LEAF_LENGTH, LEAF_WIDTH, LEAF_THICKNESS)
s3d.hole(part, BORE_DIAMETER)
x_spacing = (LEAF_LENGTH - 2 * MARGIN) / 2
hole_frames = s3d.grid(3, 2, x_spacing, LEAF_WIDTH / 2)
s3d.hole(part, HOLE_DIAMETER, on=hole_frames, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))

def ribs():
    tool = s3d.box("Rib", RIB_THICKNESS, LEAF_WIDTH, RIB_HEIGHT)
    frames = s3d.grid(10, 1, RIB_THICKNESS + RIB_SPACING).move(x=-RIB_THICKNESS / 2 - RIB_SPACING / 2, z=LEAF_THICKNESS)
    return s3d.at(tool, on=frames)

s3d.join(part, ribs())
s3d.chamfer(part, CHAMFER_SIZE, angle=45)