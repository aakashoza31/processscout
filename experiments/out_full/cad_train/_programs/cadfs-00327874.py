import sand3d as s3d

THICKNESS = 25.0
ADDED_THICKNESS = 40.0
HALF_STOCK = 122.73
STOCK_HALF_WIDTH = 38.1
RING_CENTER_Y = 439.06
RING_OUTER_RADIUS = 84.91
RING_INNER_RADIUS = 44.52
HUB_RADIUS = 102.05
HUB_HOLE_RADIUS = 11.25
SHANK_HALF_WIDTH = 38.1
SHANK_TOP = 338.12
SHANK_BOTTOM = -247.36
ARM_REACH = 480.0
ARM_WIDTH = 82.0
FLUKE_LENGTH = 150.0

hub = s3d.cylinder("hub", 2 * HUB_RADIUS, THICKNESS)
shank = s3d.extrude("shank", s3d.rect(2 * SHANK_HALF_WIDTH, SHANK_TOP - SHANK_BOTTOM), THICKNESS)
shank = s3d.at(shank, y=(SHANK_TOP + SHANK_BOTTOM) / 2)
stock = s3d.extrude("stock", s3d.poly([(-HALF_STOCK, 300.77), (-HALF_STOCK, 324.63), (0, SHANK_TOP), (HALF_STOCK, 324.63), (HALF_STOCK, 300.77), (0, 287.28)]), THICKNESS)
eye = s3d.tube("eye", 2 * RING_OUTER_RADIUS, 2 * RING_INNER_RADIUS, THICKNESS)
eye = s3d.at(eye, y=RING_CENTER_Y)
base = s3d.join(hub, shank, stock, eye)

arm_inner = HUB_RADIUS * 0 + 65.0
arm_outer = ARM_REACH
arm = s3d.extrude("arm", s3d.poly([(arm_inner, -ARM_WIDTH / 2), (arm_outer - FLUKE_LENGTH, -ARM_WIDTH / 2), (arm_outer, -ARM_WIDTH * 0.18), (arm_outer - 18.0, ARM_WIDTH * 0.18), (arm_outer - FLUKE_LENGTH * 0.35, ARM_WIDTH / 2), (arm_inner, ARM_WIDTH / 2)]), THICKNESS)
arms = s3d.at(arm, on=s3d.ring(4, 0, start=45))
fluke_profile = s3d.poly([(arm_outer - FLUKE_LENGTH, -ARM_WIDTH / 2), (arm_outer + 18.0, -ARM_WIDTH * 0.62), (arm_outer + 35.0, 0), (arm_outer + 8.0, ARM_WIDTH * 0.62), (arm_outer - FLUKE_LENGTH, ARM_WIDTH / 2)])
fluke = s3d.extrude("fluke", fluke_profile, THICKNESS)
flukes = s3d.at(fluke, on=s3d.ring(4, 0, start=45))
s3d.join(base, arms, flukes)
