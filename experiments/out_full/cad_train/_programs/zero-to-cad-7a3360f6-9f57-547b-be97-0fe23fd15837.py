import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
CHANNEL_WIDTH = 30.0
CHANNEL_DEPTH = 15.0
WALL_THICKNESS = 3.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIA = 5.0
HOLE_OFFSET_Y = 15.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 4.0
RIB_SPACING = 20.0

block = s3d.extrude("block", s3d.rect(BLOCK_LENGTH, BLOCK_WIDTH, chamfer=CHAMFER_DISTANCE), BLOCK_HEIGHT)
block = s3d.at(block, z=RIB_HEIGHT)
cut_height = BLOCK_HEIGHT + 2.0
cut_z = RIB_HEIGHT - 1.0
rail_y = CHANNEL_DEPTH / 2 - WALL_THICKNESS / 2
rail = s3d.box("rail", CHANNEL_WIDTH, WALL_THICKNESS, cut_height)
rail = s3d.at(rail, x=CHANNEL_WIDTH / 2, y=rail_y, z=cut_z)
other_rail = s3d.box("rail opposite", CHANNEL_WIDTH, WALL_THICKNESS, cut_height)
other_rail = s3d.at(other_rail, x=CHANNEL_WIDTH / 2, y=-rail_y, z=cut_z)
end = s3d.box("end", WALL_THICKNESS, CHANNEL_DEPTH - 2 * WALL_THICKNESS, cut_height)
end = s3d.at(end, x=CHANNEL_WIDTH - WALL_THICKNESS / 2, z=cut_z)
s3d.cut(block, rail, other_rail, end)
s3d.hole(block, HOLE_DIA, on=s3d.grid(2, 2, BLOCK_LENGTH - 20.0, HOLE_OFFSET_Y * 2))
rib = s3d.box("bottom rib", RIB_THICKNESS, RIB_SPACING, RIB_HEIGHT)
s3d.join(block, rib)
