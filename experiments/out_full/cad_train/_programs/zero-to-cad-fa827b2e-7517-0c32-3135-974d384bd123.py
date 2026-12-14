import sand3d as s3d

TOTAL_WIDTH = 80.0
TOTAL_HEIGHT = 60.0
THICKNESS = 12.0
WALL_THICKNESS = 2.0
HINGE_PIN_DIA = 10.0
MOUNTING_HOLE_DIA = 6.0
MOUNTING_HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 0.2

INNER_WIDTH = TOTAL_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = TOTAL_HEIGHT - 2 * WALL_THICKNESS
INNER_DEPTH = THICKNESS - 2 * WALL_THICKNESS
CUTTER_EXTRA = WALL_THICKNESS * 2
CUTTER_DEPTH = THICKNESS + CUTTER_EXTRA
MOUNTING_CUTTER_LENGTH = TOTAL_WIDTH + CUTTER_EXTRA

plate = s3d.box("Hollow plate", TOTAL_WIDTH, TOTAL_HEIGHT, THICKNESS)
interior = s3d.at(s3d.box("Interior", INNER_WIDTH, INNER_HEIGHT, INNER_DEPTH), z=WALL_THICKNESS)
s3d.cut(plate, interior)
s3d.hole(plate, HINGE_PIN_DIA, depth=CUTTER_DEPTH)
mounting_tool = s3d.cylinder("Mount hole tool", MOUNTING_HOLE_DIA, MOUNTING_CUTTER_LENGTH)
mounting_tool = s3d.at(mounting_tool, rx=0, ry=90, x=-MOUNTING_CUTTER_LENGTH / 2)
mounting_tool = s3d.at(mounting_tool, on=s3d.grid(1, 2, 0, MOUNTING_HOLE_SPACING))
mounting_tool = s3d.at(mounting_tool, z=THICKNESS / 2)
s3d.cut(plate, mounting_tool)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=30)