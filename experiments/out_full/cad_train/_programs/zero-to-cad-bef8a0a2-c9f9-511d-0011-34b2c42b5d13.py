import sand3d as s3d
RAIL_LENGTH = 80.0
RAIL_WIDTH = 30.0
RAIL_HEIGHT = 12.0
LIP_HEIGHT = 4.0
POCKET_WIDTH = 10.0
POCKET_HEIGHT = 6.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
SLOT_WIDTH = 3.0
SLOT_DEPTH = 2.0
SLOT_OFFSET = 8.0
FILLET_RADIUS = 1.0
MOUNT_HOLE_DIA = 3.0
MOUNT_SPACING = 25.0
JOIN_OVERLAP = FILLET_RADIUS / 100.0
CUTTER_EXTRA = RAIL_WIDTH + LIP_HEIGHT + RAIL_HEIGHT
rail = s3d.extrude("Rail", s3d.rect(RAIL_WIDTH, RAIL_HEIGHT), RAIL_LENGTH)
pocket = s3d.at(s3d.extrude("Pocket cutter", s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), RAIL_LENGTH + CUTTER_EXTRA), z=0)
s3d.cut(rail, pocket)
lip = s3d.at(s3d.box("Lip", RAIL_WIDTH, LIP_HEIGHT + JOIN_OVERLAP, RAIL_LENGTH), y=RAIL_HEIGHT / 2 + LIP_HEIGHT / 2 - JOIN_OVERLAP / 2)
s3d.join(rail, lip)
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT + JOIN_OVERLAP), on=s3d.grid(2, 1, RIB_SPACING).move(y=-RAIL_HEIGHT/2 + RIB_HEIGHT/2).move(z=-RIB_HEIGHT))
s3d.join(rail, ribs)
slot = s3d.at(s3d.box("Sensor slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_DEPTH + CUTTER_EXTRA), x=SLOT_OFFSET, z=RAIL_LENGTH - SLOT_DEPTH/2)
s3d.cut(rail, slot)
hole_frames = s3d.ring(2, MOUNT_SPACING/2, angle=0, on=s3d.Frame((0, 0, RAIL_LENGTH/2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(rail, MOUNT_HOLE_DIA, depth=CUTTER_EXTRA, on=hole_frames)
s3d.chamfer(rail, FILLET_RADIUS, edges="bottom")
s3d.transform(rail, y=-2)