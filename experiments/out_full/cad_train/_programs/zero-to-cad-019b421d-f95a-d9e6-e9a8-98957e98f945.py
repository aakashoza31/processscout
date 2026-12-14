import sand3d as s3d

RAIL_LENGTH = 80.0
FLANGE_WIDTH = 70.0
FLANGE_THICK = 10.0
WEB_HEIGHT = 30.0
WEB_THICK = 20.0
KEYSEAT_WIDTH = 30.0
KEYSEAT_DEPTH = 5.0
KEYSEAT_HEIGHT = 8.0
FILLET_RADIUS = 2.0
HOLE_DIA = 4.0
HOLE_SPACING = 20.0

rail = s3d.extrude("Rail", s3d.poly([
    (-FLANGE_WIDTH / 2, -WEB_HEIGHT / 2 - FLANGE_THICK),
    (FLANGE_WIDTH / 2, -WEB_HEIGHT / 2 - FLANGE_THICK),
    (FLANGE_WIDTH / 2, -WEB_HEIGHT / 2),
    (WEB_THICK / 2, -WEB_HEIGHT / 2),
    (WEB_THICK / 2, WEB_HEIGHT / 2),
    (FLANGE_WIDTH / 2, WEB_HEIGHT / 2),
    (FLANGE_WIDTH / 2, WEB_HEIGHT / 2 + FLANGE_THICK),
    (-FLANGE_WIDTH / 2, WEB_HEIGHT / 2 + FLANGE_THICK),
    (-FLANGE_WIDTH / 2, WEB_HEIGHT / 2),
    (-WEB_THICK / 2, WEB_HEIGHT / 2),
    (-WEB_THICK / 2, -WEB_HEIGHT / 2),
    (-FLANGE_WIDTH / 2, -WEB_HEIGHT / 2),
]), RAIL_LENGTH)
s3d.fillet(rail, FILLET_RADIUS, edges="side")
upper_face = s3d.Frame((0, WEB_HEIGHT / 2 + FLANGE_THICK, RAIL_LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(rail, s3d.rect(KEYSEAT_WIDTH, KEYSEAT_HEIGHT), depth=KEYSEAT_DEPTH, on=upper_face)
s3d.hole(rail, HOLE_DIA, on=s3d.grid(4, 1, HOLE_SPACING, on=upper_face))