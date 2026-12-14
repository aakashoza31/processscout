import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 70.0
PLATE_THICKNESS = 6.0
HEX_FLAT_TO_FLAT = 30.0
EDGE_FILLET = 1.0
HEX_CHAMFER = 0.5
HOLE_RADIUS = 3.0
HOLE_PITCH = 20.0
HOLE_ROWS = 4
HOLE_COLS = 4
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=EDGE_FILLET), PLATE_THICKNESS)
s3d.at(plate, z=6.0)
hex_tool = s3d.extrude("Hex opening", s3d.polygon(6, HEX_FLAT_TO_FLAT), PLATE_THICKNESS + 12.0)
s3d.at(hex_tool, z=3.0)
s3d.cut(plate, hex_tool)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_PITCH, HOLE_PITCH))
outer = s3d.cylinder("Groove outer", PLATE_WIDTH - 10.0, GROOVE_DEPTH)
s3d.at(outer, z=10.0)
inner = s3d.cylinder("Groove core", PLATE_WIDTH - 10.0 - 2.0 * GROOVE_WIDTH, GROOVE_DEPTH + PLATE_THICKNESS)
s3d.at(inner, z=7.0)
groove = s3d.cut(outer, inner)
s3d.cut(plate, groove)
rib_x = s3d.box("Rib X", RIB_WIDTH, PLATE_DEPTH, RIB_HEIGHT)
s3d.at(rib_x, z=3.0)
rib_y = s3d.box("Rib Y", PLATE_WIDTH, RIB_WIDTH, RIB_HEIGHT)
s3d.at(rib_y, z=0.0)
s3d.join(plate, rib_x, rib_y)