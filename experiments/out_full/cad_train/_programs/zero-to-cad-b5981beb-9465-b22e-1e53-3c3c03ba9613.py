import sand3d as s3d

TOTAL_SIZE = 80.0
BAR_WIDTH = 20.0
PANEL_THICKNESS = 5.0
CORNER_CHAMFER = 2.0
HOLE_DIAMETER = 5.0
HOLE_MARGIN = 5.0
EMBOSS_RADIUS = 8.0
EMBOSS_HEIGHT = 2.0
RIB_MARGIN = 3.0
RIB_HEIGHT = 1.0

corner_size = (TOTAL_SIZE - BAR_WIDTH) / 2
corner_offset = BAR_WIDTH / 2 + corner_size / 2
hole_offset = TOTAL_SIZE / 2 - HOLE_MARGIN - HOLE_DIAMETER / 2
rib_width = BAR_WIDTH - 2 * RIB_MARGIN
half_size = TOTAL_SIZE / 2
half_bar = BAR_WIDTH / 2

panel = s3d.extrude("CrossPanel", s3d.poly([(-half_size, -half_bar), (-half_bar, -half_bar), (-half_bar, -half_size), (half_bar, -half_size), (half_bar, -half_bar), (half_size, -half_bar), (half_size, half_bar), (half_bar, half_bar), (half_bar, half_size), (-half_bar, half_size), (-half_bar, half_bar), (-half_size, half_bar)]), PANEL_THICKNESS)
s3d.chamfer(panel, CORNER_CHAMFER, edges="all")
rib = s3d.at(s3d.box("UndersideRib", rib_width, TOTAL_SIZE, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(panel, rib)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.ring(4, hole_offset, angle=360).turn(rz=45))
boss = s3d.at(s3d.cylinder("CentralBoss", 2 * EMBOSS_RADIUS, EMBOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss)