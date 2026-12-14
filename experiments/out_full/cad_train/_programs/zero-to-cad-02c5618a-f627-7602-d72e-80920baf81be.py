import sand3d as s3d

HEX_ACROSS_FLATS = 30.0
HEX_RADIUS = HEX_ACROSS_FLATS / (2 * 0.866)
HEX_DIAMETER = 2 * HEX_RADIUS
KNOB_HEIGHT = 40.0
EDGE_FILLET = 0.5
TOP_EDGE_FILLET = 0.2
SLOT_WIDTH = 5.0
SLOT_OFFSET = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_OFFSET = 12.0
CENTER_BORE_DIA = 6.0

knob = s3d.extrude("Knob", s3d.polygon(6, HEX_DIAMETER), KNOB_HEIGHT)
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, KNOB_HEIGHT, KNOB_HEIGHT + 2 * EDGE_FILLET), x=SLOT_OFFSET)
s3d.cut(knob, slot)
s3d.hole(knob, CENTER_BORE_DIA)
s3d.hole(knob, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, 2 * MOUNT_OFFSET, 2 * MOUNT_OFFSET))
s3d.chamfer(knob, EDGE_FILLET, angle=89)
s3d.fillet(knob, TOP_EDGE_FILLET, edges="top")