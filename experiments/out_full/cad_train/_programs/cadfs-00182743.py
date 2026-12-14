import sand3d as s3d

PLATE_WIDTH = 100
PLATE_HEIGHT = 100
PLATE_THICKNESS = 10
BOSS_RADIUS = 3.75
BOSS_HEIGHT = 5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
boss = s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss_frames = [s3d.Frame((0, 0, PLATE_THICKNESS)), s3d.Frame((18, 0, PLATE_THICKNESS)), s3d.Frame((18, -20, PLATE_THICKNESS)), s3d.Frame((-4, -20, PLATE_THICKNESS)), s3d.Frame((-28, -20, PLATE_THICKNESS)), s3d.Frame((-28, 6, PLATE_THICKNESS)), s3d.Frame((-28, 34, PLATE_THICKNESS))]
bosses = s3d.at(boss, on=boss_frames)
s3d.join(plate, bosses)