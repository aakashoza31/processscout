import sand3d as s3d

FLANGE_RADIUS = 112.5
FLANGE_THICKNESS = 20.0
HUB_RADIUS = 40.0
HUB_STRAIGHT_HEIGHT = 30.0
HUB_TOP_RADIUS = 25.44
HUB_TAPER_HEIGHT = 40.0
BORE_RADIUS = 19.05
UNDERSIDE_RECESS_RADIUS = 42.55
UNDERSIDE_RECESS_DEPTH = 10.0
SLOT_WIDTH = 14.0
SLOT_INNER_RADIUS = 53.5
SLOT_OUTER_RADIUS = 90.5
SLOT_COUNT = 10

flange = s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS)
hub = s3d.at(s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_STRAIGHT_HEIGHT), z=FLANGE_THICKNESS)
s3d.join(flange, hub)
taper = s3d.at(s3d.cone("Hub taper", HUB_RADIUS * 2, HUB_TAPER_HEIGHT, d2=HUB_TOP_RADIUS * 2), z=FLANGE_THICKNESS + HUB_STRAIGHT_HEIGHT)
s3d.join(flange, taper)
slot_profile = s3d.slot(SLOT_OUTER_RADIUS - SLOT_INNER_RADIUS + SLOT_WIDTH, SLOT_WIDTH)
slots = s3d.extrude("Slot cutters", slot_profile, FLANGE_THICKNESS + 2)
slots = s3d.at(slots, x=(SLOT_INNER_RADIUS + SLOT_OUTER_RADIUS) / 2, z=-1)
s3d.cut(flange, s3d.at(slots, on=s3d.ring(SLOT_COUNT, 0).turn()))
s3d.hole(flange, BORE_RADIUS * 2)
s3d.pocket(flange, s3d.circle(UNDERSIDE_RECESS_RADIUS * 2), depth=UNDERSIDE_RECESS_DEPTH, on=flange.face("bottom"))