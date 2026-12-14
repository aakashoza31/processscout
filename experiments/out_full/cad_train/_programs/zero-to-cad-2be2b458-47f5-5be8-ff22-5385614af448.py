import sand3d as s3d

OVERALL_DIAMETER = 60
BODY_LENGTH = 30
WALL_THICKNESS = 2
CENTRAL_HOLE_DIAMETER = 8
PORT_DIAMETER = 6
PORT_OFFSET = 15
FILLET_RADIUS = 1
CHAMFER_DEPTH = 0.5
RIB_HEIGHT = 4
RIB_WIDTH = 4
RIB_SPACING = 12
SLOT_WIDTH = 4
SLOT_LENGTH = 20

body = s3d.box("Parametric part", OVERALL_DIAMETER, OVERALL_DIAMETER, BODY_LENGTH)
boss = s3d.at(s3d.cylinder("boss", OVERALL_DIAMETER - 2 * WALL_THICKNESS, WALL_THICKNESS), z=BODY_LENGTH)
s3d.join(body, boss)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
# The slot enters from the +X side and is centred on the base edge.
slot = s3d.box("side slot", BODY_LENGTH / 2, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=OVERALL_DIAMETER / 2 - BODY_LENGTH / 4, z=0)
s3d.cut(body, slot)
# A port lies on the +X face, offset along Y, with its centre at the base edge.
port_frame = s3d.Frame((OVERALL_DIAMETER / 2, PORT_OFFSET, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, PORT_DIAMETER, depth=WALL_THICKNESS, on=port_frame)
s3d.chamfer(body, CHAMFER_DEPTH, edges="bottom")