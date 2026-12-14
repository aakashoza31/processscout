import sand3d as s3d

OUTER_RADIUS = 45.0
GEAR_THICKNESS = 10.0
BOSS_RADIUS = 15.0
INNER_RADIUS = 30.0
TOOTH_DEPTH = 5.0
TOOTH_WIDTH = 4.0
NUM_TEETH = 20
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIAMETER = 5.0

gear = s3d.cylinder("Gear", 2 * OUTER_RADIUS, GEAR_THICKNESS)
tooth_profile = s3d.poly([
    (-TOOTH_DEPTH / 2 + CHAMFER_SIZE, -TOOTH_WIDTH / 2),
    (TOOTH_DEPTH / 2 - CHAMFER_SIZE, -TOOTH_WIDTH / 2),
    (TOOTH_DEPTH / 2, -TOOTH_WIDTH / 2 + CHAMFER_SIZE),
    (TOOTH_DEPTH / 2, TOOTH_WIDTH / 2 - CHAMFER_SIZE),
    (TOOTH_DEPTH / 2 - CHAMFER_SIZE, TOOTH_WIDTH / 2),
    (-TOOTH_DEPTH / 2 + CHAMFER_SIZE, TOOTH_WIDTH / 2),
    (-TOOTH_DEPTH / 2, TOOTH_WIDTH / 2 - CHAMFER_SIZE),
    (-TOOTH_DEPTH / 2, -TOOTH_WIDTH / 2 + CHAMFER_SIZE),
])
tooth_tool = s3d.extrude("Tooth cutter", tooth_profile, 2 * GEAR_THICKNESS)
tooth_tool = s3d.at(tooth_tool, z=-GEAR_THICKNESS / 2, x=INNER_RADIUS)
tooth_tools = s3d.at(tooth_tool, on=s3d.ring(NUM_TEETH, 0))
s3d.cut(gear, tooth_tools)
s3d.hole(gear, MOUNT_HOLE_DIAMETER)