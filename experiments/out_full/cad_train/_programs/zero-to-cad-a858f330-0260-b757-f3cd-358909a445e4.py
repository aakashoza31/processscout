import sand3d as s3d

GEAR_OUTER_DIA = 80.0
GEAR_THICKNESS = 20.0
CENTRAL_HOLE_DIA = 20.0
BEVEL_ANGLE_DEG = 65.0
MOUNTING_HOLE_DIA = 8.0
MOUNTING_HOLE_OFFSET = 30.0
TOOTH_WIDTH = 4.0
TOOTH_COUNT = 24
KNURL_WIDTH = 3.0
KNURL_DEPTH = 2.0
KNURL_PITCH = 8.0
KNURL_MARGIN = 5.0

gear = s3d.cylinder("Gear", GEAR_OUTER_DIA, GEAR_THICKNESS)
s3d.hole(gear, CENTRAL_HOLE_DIA)
s3d.hole(gear, MOUNTING_HOLE_DIA, on=[(-MOUNTING_HOLE_OFFSET, 0), (MOUNTING_HOLE_OFFSET, 0), (0, -MOUNTING_HOLE_OFFSET), (0, MOUNTING_HOLE_OFFSET)])
slot_tool = s3d.box("Tooth slot", TOOTH_WIDTH, GEAR_THICKNESS, GEAR_THICKNESS + 2 * TOOTH_WIDTH)
slot_frames = s3d.ring(TOOTH_COUNT, GEAR_OUTER_DIA / 2 + TOOTH_WIDTH / 2).move(z=GEAR_THICKNESS / 2)
slot_tools = s3d.at(slot_tool, on=slot_frames)
s3d.cut(gear, slot_tools)
grid_radius = GEAR_OUTER_DIA / 2 - KNURL_MARGIN
pocket_count = int((2 * grid_radius) // KNURL_PITCH) + 1
pocket_frames = s3d.grid(pocket_count, pocket_count, KNURL_PITCH).move(x=-grid_radius, y=-grid_radius, z=0)
pocket_tool = s3d.cylinder("Knurl pocket", KNURL_WIDTH, KNURL_DEPTH)
pocket_tools = s3d.at(pocket_tool, on=pocket_frames)
s3d.cut(gear, pocket_tools)