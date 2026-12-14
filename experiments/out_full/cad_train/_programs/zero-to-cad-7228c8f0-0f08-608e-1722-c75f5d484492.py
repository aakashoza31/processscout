import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
WALL_THICKNESS = 3.0
BORE_RADIUS = 6.0
CHAMFER_SIZE = 1.5
HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 10.0

OUTER_LENGTH = ARM_LENGTH + 2 * WALL_THICKNESS
OUTER_WIDTH = ARM_WIDTH + 2 * WALL_THICKNESS
OUTER_HEIGHT = ARM_THICKNESS + 2 * WALL_THICKNESS
HOLE_Y = ARM_WIDTH / 2 - WALL_THICKNESS - HOLE_OFFSET_Y

body = s3d.extrude("Arm", s3d.rect(OUTER_LENGTH, OUTER_WIDTH), OUTER_HEIGHT)
s3d.fillet(body, WALL_THICKNESS, edges="all")
cavity = s3d.at(s3d.box("Interior cavity", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
bore = s3d.at(s3d.cylinder("Bore cutter", 2 * BORE_RADIUS, OUTER_LENGTH), on=s3d.Frame((0, 0, BORE_RADIUS - WALL_THICKNESS), normal=(1, 0, 0)))
s3d.cut(body, bore)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_Y, z=OUTER_HEIGHT / 2))