import sand3d as s3d

EXTRUSION_LENGTH = 80.0
OUTER_WIDTH = 30.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 1.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 12.0
RIB_CENTER_Z = 10.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 25.0
HOLE_START_Z = 15.0

inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - 2 * WALL_THICKNESS
inner_length = EXTRUSION_LENGTH - 2 * WALL_THICKNESS
base = s3d.box("Hollow enclosure", inner_width, inner_height, inner_length)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="bottom")
hole_frames = s3d.grid(1, 3, 0, HOLE_SPACING, on=s3d.Frame((inner_width / 2, 0, HOLE_START_Z + HOLE_SPACING)).turn(ry=90))
s3d.hole(base, HOLE_DIAMETER, on=hole_frames)
