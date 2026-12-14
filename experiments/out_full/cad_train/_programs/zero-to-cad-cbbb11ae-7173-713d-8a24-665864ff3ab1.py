import sand3d as s3d

WIDTH = 30.0
THICKNESS = 12.0
LENGTH = 100.0
FILLET_RADIUS = 3.0
CHAMFER = 0.5
SLOT_COUNT = 5
SLOT_SPACING = 18.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = 8.0

rail = s3d.extrude("WallMountRail", s3d.rect(WIDTH, THICKNESS, r=FILLET_RADIUS), LENGTH)
s3d.chamfer(rail, CHAMFER, edges="top bottom", angle=30.0)
slots = s3d.rect(SLOT_WIDTH, SLOT_DEPTH)
slot_frames = [s3d.Frame((WIDTH / 2, 0, LENGTH / 2 + i * SLOT_SPACING), normal=(1, 0, 0), up=(0, 0, 1)) for i in range(3)]
s3d.pocket(rail, slots, depth=THICKNESS / 2 + FILLET_RADIUS + CHAMFER, on=slot_frames)
slot_frames = [s3d.Frame((-WIDTH / 2, 0, LENGTH / 2 + i * SLOT_SPACING), normal=(-1, 0, 0), up=(0, 0, 1)) for i in range(3)]
s3d.pocket(rail, slots, depth=THICKNESS / 2 + FILLET_RADIUS + CHAMFER, on=slot_frames)
