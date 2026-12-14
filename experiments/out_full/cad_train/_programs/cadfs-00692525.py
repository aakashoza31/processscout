import sand3d as s3d

OUTER_RADIUS = 50.59
FLOOR_RADIUS = 49.99
RIM_INNER_RADIUS = 46.0
FLOOR_THICKNESS = 0.6
RIM_HEIGHT = 2.78
SLOT_WIDTH = 7.0
CUT_DEPTH = 1.0

# Slot centres and overall lengths read from the one-quadrant sketch, rounded to 0.01 mm.
SLOT_CENTRES = [(19.10, -7.5), (23.33, -22.5), (14.74, -37.5)]
SLOT_LENGTHS = [53.19, 31.65, 15.48]

tray = s3d.revolve("tray", [(0, 0), (FLOOR_RADIUS, 0), (OUTER_RADIUS, FLOOR_THICKNESS), (OUTER_RADIUS, RIM_HEIGHT), (RIM_INNER_RADIUS, RIM_HEIGHT), (RIM_INNER_RADIUS, FLOOR_THICKNESS), (0, FLOOR_THICKNESS)])
s3d.fillet(tray, 0.35)

for centre, length in zip(SLOT_CENTRES, SLOT_LENGTHS):
    slot = s3d.extrude("slot", s3d.slot(length, SLOT_WIDTH), FLOOR_THICKNESS + 0.55)
    cutters = s3d.at(slot, on=s3d.ring(4, 0).move(x=centre[0], y=centre[1]), z=-0.2)
    s3d.cut(tray, cutters)