import sand3d as s3d

OUTER_DIAMETER = 60.0
BELLOWS_LENGTH = 80.0
WALL_THICKNESS = 2.5
CORRUGATION_HEIGHT = 5.0
NUMBER_OF_CORRUGATIONS = 6
PAD_DIAMETER = 25.0
PAD_DEPTH = 4.0
PAD_FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_CIRCLE_RADIUS = 15.0
CHAMFER_SIZE = 1.0

outer_radius = OUTER_DIAMETER / 2
step = BELLOWS_LENGTH / NUMBER_OF_CORRUGATIONS
# Revolve section: outer corrugations followed by the inward-offset inner wall.
bellows_section = [(0, 0), (outer_radius, 0), (outer_radius + CORRUGATION_HEIGHT, step), (outer_radius - CORRUGATION_HEIGHT, 2 * step), (outer_radius + CORRUGATION_HEIGHT, 3 * step), (outer_radius - CORRUGATION_HEIGHT, 4 * step), (outer_radius + CORRUGATION_HEIGHT, 5 * step), (outer_radius, BELLOWS_LENGTH), (outer_radius - WALL_THICKNESS, BELLOWS_LENGTH), (outer_radius + CORRUGATION_HEIGHT - WALL_THICKNESS, 5 * step), (outer_radius - CORRUGATION_HEIGHT - WALL_THICKNESS, 4 * step), (outer_radius + CORRUGATION_HEIGHT - WALL_THICKNESS, 3 * step), (outer_radius - CORRUGATION_HEIGHT - WALL_THICKNESS, 2 * step), (outer_radius + CORRUGATION_HEIGHT - WALL_THICKNESS, step), (outer_radius - WALL_THICKNESS, 0)]
bellows = s3d.revolve("Bellows", bellows_section)
pad_tool = s3d.at(s3d.cylinder("PadRecessTool", PAD_DIAMETER, PAD_DEPTH + WALL_THICKNESS), x=outer_radius + (PAD_DEPTH - WALL_THICKNESS) / 2, z=BELLOWS_LENGTH / 2, ry=90)
s3d.cut(bellows, pad_tool)
hole_frames = s3d.grid(NUMBER_OF_CORRUGATIONS, 1, MOUNT_HOLE_CIRCLE_RADIUS, 0, on=s3d.Frame((-2.5 * MOUNT_HOLE_CIRCLE_RADIUS, 0, BELLOWS_LENGTH / 2), normal=(1, 0, 0), up=(0, 1, 0)))
s3d.hole(bellows, MOUNT_HOLE_DIA, on=hole_frames)