import sand3d as s3d
BASE_RADIUS = 30
BASE_HEIGHT = 5
RIB_THICKNESS = 4
RIB_HEIGHT = 3
RIB_FILLET = 0.8
CENTRAL_HOLE_RADIUS = 5
SLOT_WIDTH = 6
SLOT_LENGTH = 45

base = s3d.cylinder("Parametric plate", BASE_RADIUS * 2, BASE_HEIGHT)
rib = s3d.tube("annular rib", (BASE_RADIUS + RIB_THICKNESS) * 2, BASE_RADIUS * 2, RIB_HEIGHT)
s3d.fillet(rib, RIB_FILLET, edges="top")
s3d.join(base, rib)
s3d.hole(base, CENTRAL_HOLE_RADIUS * 2)
slot = s3d.at(s3d.box("slot cutter", SLOT_LENGTH, SLOT_WIDTH, BASE_HEIGHT + RIB_HEIGHT), y=-(BASE_RADIUS / 2), z=0)
s3d.cut(base, slot)
