import sand3d as s3d

OUTER_WIDTH = 285
OUTER_DEPTH = 170
OUTER_HEIGHT = 37
FLOOR_THICKNESS = 5
POCKET_DEPTH = OUTER_HEIGHT - FLOOR_THICKNESS

tray = s3d.box("Tray", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
tray = s3d.pocket(tray, s3d.rect(105, 80), depth=POCKET_DEPTH, on=s3d.Frame((85, 40, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(105, 75), depth=POCKET_DEPTH, on=s3d.Frame((85, -42.5, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(35, 10), depth=POCKET_DEPTH, on=s3d.Frame((10, 75, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(35, 40), depth=POCKET_DEPTH, on=s3d.Frame((10, 45, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(35, 100), depth=POCKET_DEPTH, on=s3d.Frame((10, -30, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(125, 10), depth=POCKET_DEPTH, on=s3d.Frame((-75, 75, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(35, 100), depth=POCKET_DEPTH, on=s3d.Frame((-30, -30, OUTER_HEIGHT)))
tray = s3d.pocket(tray, s3d.rect(85, 100), depth=POCKET_DEPTH, on=s3d.Frame((-95, -30, OUTER_HEIGHT)))