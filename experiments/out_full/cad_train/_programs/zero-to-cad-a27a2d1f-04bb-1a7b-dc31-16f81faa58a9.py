import sand3d as s3d

ARM_LENGTH = 40.0
ARM_WIDTH = 20.0
THICKNESS = 10.0
CUTOUT_SIZE = 15.0
CHAMFER_DIST = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
RIB_THICKNESS = 3.0
RIB_SPACING = 8.0
RIB_HEIGHT = 5.0
RIB_WIDTH = ARM_WIDTH - 2 * CHAMFER_DIST
HALF_TOTAL = ARM_LENGTH + ARM_WIDTH / 2.0

cross = s3d.extrude("Cross", s3d.poly([
    (-ARM_WIDTH / 2, HALF_TOTAL),
    (-ARM_WIDTH / 2, ARM_LENGTH / 2),
    (-HALF_TOTAL, ARM_LENGTH / 2),
    (-HALF_TOTAL, -ARM_LENGTH / 2),
    (-ARM_WIDTH / 2, -ARM_LENGTH / 2),
    (-ARM_WIDTH / 2, -HALF_TOTAL),
    (ARM_WIDTH / 2, -HALF_TOTAL),
    (ARM_WIDTH / 2, -ARM_LENGTH / 2),
    (HALF_TOTAL, -ARM_LENGTH / 2),
    (HALF_TOTAL, ARM_LENGTH / 2),
    (ARM_WIDTH / 2, ARM_LENGTH / 2),
    (ARM_WIDTH / 2, HALF_TOTAL),
]), THICKNESS)
cut_tool = s3d.extrude("CenterCutout", s3d.rect(CUTOUT_SIZE, CUTOUT_SIZE), THICKNESS + 2)
s3d.at(cut_tool, z=-1)
s3d.cut(cross, cut_tool)
s3d.chamfer(cross, CHAMFER_DIST, edges="side")
s3d.hole(cross, HOLE_DIAMETER, on=[
    (ARM_LENGTH - HOLE_OFFSET, 0),
    (-ARM_LENGTH + HOLE_OFFSET, 0),
    (0, ARM_LENGTH - HOLE_OFFSET),
    (0, -ARM_LENGTH + HOLE_OFFSET),
])

def rib():
    return s3d.box("Rib", RIB_THICKNESS, RIB_WIDTH, RIB_HEIGHT)

rib_tool = rib()
rib_frames = [
    s3d.Frame((11.5, 0, THICKNESS)), s3d.Frame((19.5, 0, THICKNESS)),
    s3d.Frame((27.5, 0, THICKNESS)), s3d.Frame((35.5, 0, THICKNESS)),
    s3d.Frame((-11.5, 0, THICKNESS)), s3d.Frame((-19.5, 0, THICKNESS)),
    s3d.Frame((-27.5, 0, THICKNESS)), s3d.Frame((-35.5, 0, THICKNESS)),
    s3d.Frame((0, 11.5, THICKNESS)), s3d.Frame((0, 19.5, THICKNESS)),
    s3d.Frame((0, 27.5, THICKNESS)), s3d.Frame((0, 35.5, THICKNESS)),
    s3d.Frame((0, -11.5, THICKNESS)), s3d.Frame((0, -19.5, THICKNESS)),
    s3d.Frame((0, -27.5, THICKNESS)), s3d.Frame((0, -35.5, THICKNESS)),
]
ribs = s3d.at(rib_tool, on=rib_frames)
s3d.join(cross, ribs)