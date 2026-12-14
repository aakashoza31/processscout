import sand3d as s3d

OUTER_DIAMETER = 60
INNER_HEX_FLAT = 20
COLLAR_THICKNESS = 10
SLOT_WIDTH = 6
SLOT_DEPTH = 8
MOUNT_HOLE_DIA = 5

collar = s3d.cylinder("collar", OUTER_DIAMETER, COLLAR_THICKNESS)
hex_cut = s3d.at(
    s3d.extrude("hex_cut", s3d.polygon(6, 2 * INNER_HEX_FLAT / 3**0.5), COLLAR_THICKNESS + 2),
    z=-1,
    rz=30,
)
s3d.cut(collar, hex_cut)

slot = s3d.at(
    s3d.box("slot", SLOT_WIDTH, SLOT_DEPTH, COLLAR_THICKNESS),
    x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2,
    z=-COLLAR_THICKNESS / 2,
)
s3d.cut(collar, slot)
s3d.hole(collar, MOUNT_HOLE_DIA, on=s3d.ring(4, OUTER_DIAMETER / 2 - 5))