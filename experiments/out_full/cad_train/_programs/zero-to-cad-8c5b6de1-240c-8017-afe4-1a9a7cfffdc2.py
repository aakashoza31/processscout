import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 10
WALL_THICKNESS = 4
SLOT_COUNT = 8
SLOT_WIDTH = 5
SLOT_DEPTH = WALL_THICKNESS - 1
THREAD_MINOR_DIAMETER = 12
THREAD_PITCH = 2
THREAD_HEIGHT = 1
THREAD_LENGTH = THICKNESS
CHAMFER_SIZE = 0.5

outer_radius = OUTER_DIAMETER / 2
cavity_radius = outer_radius - WALL_THICKNESS
cavity_height = THICKNESS - 2 * WALL_THICKNESS
bore_diameter = THREAD_MINOR_DIAMETER + THREAD_HEIGHT
cutter_height = THICKNESS + 2 * WALL_THICKNESS
radial_center = outer_radius - SLOT_DEPTH / 2

spacer = s3d.cylinder("Spacer", OUTER_DIAMETER, THICKNESS)
s3d.cut(spacer, s3d.at(s3d.cylinder("Internal cavity", cavity_radius * 2, cavity_height), z=WALL_THICKNESS))
s3d.hole(spacer, bore_diameter, depth=cutter_height)
slot_tool = s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, cutter_height)
s3d.cut(spacer, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, radial_center), z=THICKNESS / 2))
s3d.chamfer(spacer, CHAMFER_SIZE, angle=30)