import sand3d as s3d

PLATE_WIDTH = 100
PLATE_DEPTH = 70
PLATE_THICKNESS = 5
EDGE_FILLET = 8
HOLE_RADIUS = 6
HOLE_PITCH_X = 20
HOLE_PITCH_Y = 25
HOLES_X = 4
HOLES_Y = 3
CHAMFER_SIZE = 0.7
RIB_WIDTH = 12
RIB_HEIGHT = 2
RIB_SPACING = 20
SLOT_PROFILE_WIDTH = 22
SLOT_PROFILE_HEIGHT = 6

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=EDGE_FILLET), PLATE_THICKNESS)
s3d.at(plate, z=2)
s3d.hole(plate, HOLE_RADIUS * 2, depth=PLATE_THICKNESS + RIB_HEIGHT, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y, on=plate.face("top")))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_DEPTH, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=30), z=0.01)
s3d.join(plate, ribs)
slot_depth = PLATE_THICKNESS + RIB_HEIGHT
slot = s3d.at(s3d.box("slot cutter", slot_depth, SLOT_PROFILE_WIDTH, SLOT_PROFILE_HEIGHT), x=46, z=4.5)
s3d.cut(plate, slot)
s3d.chamfer(plate, CHAMFER_SIZE, edges="top", angle=30)
s3d.at(plate, x=-8, z=4.5)