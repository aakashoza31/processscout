import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
EDGE_CHAMFER = 1.0
SLOT_LEN = 70.0
SLOT_RADIUS = 4.0
HOLE_RADIUS = 3.0
PATTERN_RADIUS = 20.0
HOLE_COUNT = 7
RIB_HEIGHT = 2.0
RIB_THICK = 4.0
RIB_SPACING = 30.0
plate = s3d.extrude("plate", s3d.poly([(-39.5, -30), (39.5, -30), (40, -29.5), (40, 28.5), (38.5, 30), (-39.5, 30), (-40, 29.5), (-40, -29.5)]), PLATE_THICKNESS)
s3d.hole(plate, 2 * SLOT_RADIUS, on=(0, 0))
slot = s3d.extrude("slot cutter", s3d.slot(SLOT_LEN, 2 * SLOT_RADIUS), PLATE_THICKNESS + 2)
s3d.cut(plate, s3d.at(slot, z=-1))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.ring(HOLE_COUNT, PATTERN_RADIUS))
ribs = s3d.box("horizontal rib", RIB_SPACING, RIB_THICK, RIB_HEIGHT)
ribs = s3d.at(ribs, z=-RIB_HEIGHT)
vertical = s3d.box("vertical rib", RIB_THICK, RIB_SPACING, RIB_HEIGHT)
vertical = s3d.at(vertical, z=-RIB_HEIGHT)
s3d.join(plate, ribs, vertical)