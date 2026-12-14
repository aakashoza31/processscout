import sand3d as s3d

BASE_WIDTH = 70
BASE_LENGTH = 40
BASE_THICKNESS = 5
TOP_THICKNESS = 3
WALL_THICKNESS = 0.8
HOLE_DIAMETER = 6
FILLET_RADIUS = 2
CHAMFER_SIZE = 0.5
RIB_WIDTH = 5
RIB_HEIGHT = 2
RIB_SPACING = 15

top_width = BASE_WIDTH - 2 * WALL_THICKNESS
top_length = BASE_LENGTH - 2 * WALL_THICKNESS
total_height = BASE_THICKNESS + TOP_THICKNESS
base_profile = s3d.poly([(-BASE_WIDTH / 2 + CHAMFER_SIZE, 0), (BASE_WIDTH / 2 - CHAMFER_SIZE, 0), (BASE_WIDTH / 2, CHAMFER_SIZE), (BASE_WIDTH / 2, BASE_THICKNESS), (-BASE_WIDTH / 2, BASE_THICKNESS), (-BASE_WIDTH / 2, CHAMFER_SIZE)])
base = s3d.extrude("base", base_profile, BASE_LENGTH)
# The extrusion depth is along Z; build the chamfered cross-section in XZ via a box-like outline instead.
s3d.delete(base)
base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, chamfer=CHAMFER_SIZE), BASE_THICKNESS)
top = s3d.at(s3d.box("top", top_width, top_length, TOP_THICKNESS), z=BASE_THICKNESS)
s3d.fillet(top, FILLET_RADIUS, edges="top")
s3d.join(base, top)
s3d.hole(base, HOLE_DIAMETER)
