import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 4.0
CORNER_RADIUS = 5.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 4.0
HOLE_COLUMNS = 4
HOLE_ROWS = 2
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 15.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0

arc_radius = CORNER_RADIUS / (2 ** 0.5)
arc_center_x = PANEL_WIDTH / 2 - CORNER_RADIUS / 2
arc_center_y = -PANEL_HEIGHT / 2 + CORNER_RADIUS / 2
x_offset = -(arc_center_x + arc_radius - PANEL_WIDTH / 2) / 2
y_offset = -(arc_center_y - arc_radius + PANEL_HEIGHT / 2) / 2
panel = s3d.extrude("Panel", s3d.poly([(-PANEL_WIDTH/2+x_offset, -PANEL_HEIGHT/2+y_offset), (PANEL_WIDTH/2-CORNER_RADIUS+x_offset, -PANEL_HEIGHT/2+y_offset), s3d.arc(center=(arc_center_x+x_offset, arc_center_y+y_offset), r=arc_radius, start=225, end=405), (PANEL_WIDTH/2+x_offset, PANEL_HEIGHT/2+y_offset), (-PANEL_WIDTH/2+x_offset, PANEL_HEIGHT/2+y_offset)], chamfer=CHAMFER_DISTANCE), PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, boss)