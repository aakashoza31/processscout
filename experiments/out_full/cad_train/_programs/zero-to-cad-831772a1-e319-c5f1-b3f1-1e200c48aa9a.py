import sand3d as s3d

HUB_SIZE = 30.0
ARM_LENGTH = 35.0
ARM_WIDTH = 20.0
THICKNESS = 12.0
WALL_THICKNESS = 2.0
HOLE_DIAMETER = 5.0
CHAMFER_DIST = 0.5

hs = HUB_SIZE / 2
aw = ARM_WIDTH / 2
outer_extent = hs + ARM_LENGTH / 2
inner_hub = (HUB_SIZE - 2 * WALL_THICKNESS) / 2
inner_arm = (ARM_WIDTH - 2 * WALL_THICKNESS) / 2
inner_extent = hs + (ARM_LENGTH - 2 * WALL_THICKNESS) / 2
outer = s3d.extrude("cross shell", s3d.poly([(-hs, -outer_extent), (hs, -outer_extent), (hs, -aw), (outer_extent, -aw), (outer_extent, aw), (hs, aw), (hs, outer_extent), (-hs, outer_extent), (-hs, aw), (-outer_extent, aw), (-outer_extent, -aw), (-hs, -aw)], chamfer=CHAMFER_DIST), THICKNESS)
inner = s3d.extrude("cavity", s3d.poly([(-inner_hub, -inner_extent), (inner_hub, -inner_extent), (inner_hub, -inner_arm), (inner_extent, -inner_arm), (inner_extent, inner_arm), (inner_hub, inner_arm), (inner_hub, inner_extent), (-inner_hub, inner_extent), (-inner_hub, inner_arm), (-inner_extent, inner_arm), (-inner_extent, -inner_arm), (-inner_hub, -inner_arm)], chamfer=CHAMFER_DIST), THICKNESS)
s3d.cut(outer, inner)