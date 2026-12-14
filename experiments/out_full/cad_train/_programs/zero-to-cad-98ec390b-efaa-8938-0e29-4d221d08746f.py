import sand3d as s3d

HUB_RADIUS = 20.0
HUB_HEIGHT = 12.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 12.0
STEP_HEIGHT = 6.0
LOFT_STEPS = 4
WEB_SPACING = 8.0
WEB_DEPTH = 4.0
CLEARANCE_HOLE_DIA = 3.0
CLEARANCE_HOLE_PITCH = 14.0
CLEARANCE_ROWS = 2
CLEARANCE_COLS = 3
CHAMFER_DIST = 1.0

total_height = HUB_HEIGHT + LOFT_STEPS * STEP_HEIGHT
hub = s3d.cylinder("Hub", HUB_RADIUS * 2, HUB_HEIGHT)
sections = [s3d.at(s3d.rect(ARM_WIDTH * (1 - 0.1 * i), ARM_THICKNESS * (1 - 0.1 * i)), z=HUB_HEIGHT + STEP_HEIGHT * i) for i in range(LOFT_STEPS + 1)]
web = s3d.loft("Loft", *sections)
slot = s3d.box("WebClearance", ARM_WIDTH - WEB_SPACING, ARM_THICKNESS - WEB_SPACING, total_height)
slot = s3d.at(slot, z=HUB_HEIGHT + total_height / 2 - total_height / 2)
s3d.cut(web, slot)
s3d.join(hub, web)
side = s3d.Frame((0, 0, HUB_HEIGHT + total_height - total_height / 2), normal=(-1, 0, 0), up=(0, 0, 1))
s3d.hole(hub, CLEARANCE_HOLE_DIA, depth=HUB_RADIUS * 2 + ARM_WIDTH,
         on=s3d.grid(CLEARANCE_COLS, CLEARANCE_ROWS, CLEARANCE_HOLE_PITCH, CLEARANCE_HOLE_PITCH, on=side))
s3d.chamfer(hub, CHAMFER_DIST, angle=60)
