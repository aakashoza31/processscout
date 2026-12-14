import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
DISC_THICKNESS = 12.0
CLIP_RING_WIDTH = 10.0
SLOT_WIDTH = 2.0
SLOT_COUNT = 12
CHAMFER_DISTANCE = 0.5

clip_radius = OUTER_DIAMETER / 2 - CLIP_RING_WIDTH / 2
slot_length = CLIP_RING_WIDTH * 0.95
disc = s3d.cylinder("Disc", OUTER_DIAMETER, DISC_THICKNESS)
s3d.chamfer(disc, CHAMFER_DISTANCE, angle=30)
tool = s3d.box("slot cutter", slot_length, SLOT_WIDTH, DISC_THICKNESS + 2 * CHAMFER_DISTANCE)
tool = s3d.at(tool, x=clip_radius, z=-CHAMFER_DISTANCE)
tools = [s3d.at(s3d.copy(tool), rz=a) for a in (0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330)]
s3d.cut(disc, tools)
s3d.delete(tool)