import sand3d as s3d

GEAR_TEETH = 24
GEAR_OUTER_RADIUS = 40.0
HUB_DIAMETER = 30.0
TOOTH_DEPTH = 5.0
GROUP_OFFSET = 1.0
GEAR_THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = HUB_DIAMETER
CHAMFER_SIZE = 0.5

profile = s3d.polygon(GEAR_TEETH * 2, GEAR_OUTER_RADIUS * 2)
gear = s3d.extrude("Gear", profile, GEAR_THICKNESS)
s3d.pocket(gear, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=GEAR_THICKNESS, on=gear.face("top"))
s3d.chamfer(gear, CHAMFER_SIZE)
