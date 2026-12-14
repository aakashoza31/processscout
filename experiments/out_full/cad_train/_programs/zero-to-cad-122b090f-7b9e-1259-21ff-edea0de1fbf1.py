import sand3d as s3d

OUTER_RADIUS = 45.0
WALL_THICKNESS = 2.0
AXIAL_LENGTH = 30.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = WALL_THICKNESS + 1.0
HOLE_DIAMETER = 4.0
NUMBER_OF_HOLES = 15
CHAMFER_SIZE = 0.5

hole_center_radius = OUTER_RADIUS - WALL_THICKNESS / 2
hole_depth = WALL_THICKNESS + 2
shell = s3d.cylinder("shell", 2 * OUTER_RADIUS, AXIAL_LENGTH)
inner = s3d.at(s3d.cylinder("inner_cavity", 2 * (OUTER_RADIUS - WALL_THICKNESS), AXIAL_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(shell, inner)
s3d.chamfer(shell, CHAMFER_SIZE, edges="top bottom", angle=30)
slot = s3d.at(s3d.box("slot", SLOT_WIDTH, AXIAL_LENGTH + 2, SLOT_HEIGHT), x=hole_center_radius, z=(AXIAL_LENGTH - SLOT_HEIGHT) / 2)
s3d.cut(shell, slot)
hole_tool = s3d.at(s3d.cylinder("hole_tool", HOLE_DIAMETER, hole_depth), x=hole_center_radius - hole_depth / 2, z=AXIAL_LENGTH / 2 - hole_depth / 2, ry=90)
s3d.cut(shell, s3d.at(hole_tool, on=s3d.ring(NUMBER_OF_HOLES, 0)))